from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
import secrets
import string
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST
from .forms import LoginForm, RegistrationForm, ReservationForm, UserSettingsForm
from .models import Package, Reservation, Staff, UserSettings
import sqlite3
from pathlib import Path
import os
from django.conf import settings


def home(request):
    return render(request, 'hotel/home.html')


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            admin_username = os.getenv('LIV_HOTEL_ADMIN_USERNAME')
            admin_password = os.getenv('LIV_HOTEL_ADMIN_PASSWORD')
            if admin_username and admin_password and username == admin_username and password == admin_password:
                user, created = User.objects.get_or_create(username=admin_username)
                if created:
                    user.set_password(admin_password)
                    user.is_staff = True
                    user.is_superuser = True
                    user.save()
                login(request, user)
                return redirect('hotel:package_list')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('hotel:package_list')
            else:
                messages.error(request, 'Invalid credentials')
    else:
        form = LoginForm()
    return render(request, 'hotel/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('hotel:login')


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password1']
            )
            messages.success(request, 'Registration successful. Please login.')
            return redirect('hotel:login')
    else:
        form = RegistrationForm()
    return render(request, 'hotel/register.html', {'form': form})


def _legacy_packages():
    db_path = Path(settings.DATABASES['default']['NAME'])
    if not db_path.exists():
        return []
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT id, name, cost_per_person, description, complementary FROM Packages ORDER BY id').fetchall()
    conn.close()
    return [dict(row) for row in rows]


def _legacy_reservations():
    db_path = Path(settings.DATABASES['default']['NAME'])
    if not db_path.exists():
        return []
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT id, full_name, email, mobile, reservation_date, no_of_pax, total_cost, status, created_date FROM Reservations ORDER BY reservation_date DESC, id').fetchall()
    conn.close()
    return [dict(row) for row in rows]


def _new_reservation_id():
    alphabet = string.ascii_uppercase + string.digits
    while True:
        reservation_id = 'R' + ''.join(secrets.choice(alphabet) for _ in range(9))
        if not Reservation.objects.filter(pk=reservation_id).exists():
            return reservation_id


@login_required
def package_list(request):
    packages = list(Package.objects.all())
    if not packages:
        packages = _legacy_packages()
    query = request.GET.get('q')
    if query:
        if isinstance(packages[0], Package):
            packages = [p for p in packages if query.lower() in p.name.lower()]
        else:
            packages = [p for p in packages if query.lower() in p['name'].lower()]
    return render(request, 'hotel/package_list.html', {'packages': packages, 'query': query})


@login_required
def package_detail(request, pk):
    package = get_object_or_404(Package, pk=pk)
    return render(request, 'hotel/package_detail.html', {'package': package})


@login_required
def reservation_list(request):
    reservations = Reservation.objects.all() if request.user.is_staff else Reservation.objects.filter(owner=request.user)
    reservations = list(reservations.order_by('-reservation_date', 'id'))
    # Legacy SQLite rows do not have a Django user owner; staff may review them,
    # but they must never be exposed to a customer account.
    if not reservations and request.user.is_staff:
        reservations = _legacy_reservations()
    return render(request, 'hotel/reservation_list.html', {
        'reservations': reservations,
        'is_admin': request.user.is_staff,
    })


@login_required
def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.id = _new_reservation_id()
            reservation.owner = request.user
            reservation.save()
            messages.success(request, 'Reservation created successfully.')
            return redirect('hotel:reservation_list')
    else:
        form = ReservationForm()
    return render(request, 'hotel/reservation_form.html', {'form': form, 'is_edit': False})


@login_required
def reservation_edit(request, pk):
    reservations = Reservation.objects.all() if request.user.is_staff else Reservation.objects.filter(owner=request.user)
    reservation = get_object_or_404(reservations, pk=pk)
    if request.method == 'POST':
        form = ReservationForm(request.POST, instance=reservation)
        if form.is_valid():
            form.save()
            messages.success(request, 'Reservation updated successfully.')
            return redirect('hotel:reservation_list')
    else:
        form = ReservationForm(instance=reservation)
    return render(request, 'hotel/reservation_form.html', {'form': form, 'is_edit': True})


@login_required
@require_POST
def reservation_cancel(request, pk):
    reservations = Reservation.objects.all() if request.user.is_staff else Reservation.objects.filter(owner=request.user)
    reservation = get_object_or_404(reservations, pk=pk)
    reservation.status = 'Cancelled'
    reservation.save()
    messages.success(request, 'Reservation cancelled successfully.')
    return redirect('hotel:reservation_list')


@login_required
def user_settings(request):
    settings_obj, _ = UserSettings.objects.get_or_create(username=request.user.username)
    if request.method == 'POST':
        form = UserSettingsForm(request.POST, instance=settings_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully.')
            return redirect('hotel:settings')
    else:
        form = UserSettingsForm(instance=settings_obj)
    return render(request, 'hotel/settings.html', {'form': form})
