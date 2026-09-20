from django.conf import settings
from django.db import models


def reservation_cost(no_of_pax: int) -> int:
    if no_of_pax <= 15:
        return 3000 * no_of_pax
    if no_of_pax <= 25:
        return 2500 * no_of_pax
    if no_of_pax <= 50:
        return 1500 * no_of_pax
    return 1000 * no_of_pax


class Package(models.Model):
    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    cost_per_person = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    complementary = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    id = models.CharField(max_length=10, primary_key=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='hotel_reservations',
    )
    full_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    mobile = models.CharField(max_length=15, blank=True)
    reservation_date = models.DateField()
    no_of_pax = models.PositiveIntegerField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_cost = reservation_cost(self.no_of_pax)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.full_name} - {self.id}"


class Staff(models.Model):
    DEPARTMENT_CHOICES = [
        ('Maintenance', 'Maintenance'),
        ('Kitchen', 'Kitchen'),
        ('Housekeeping', 'Housekeeping'),
        ('Banquets', 'Banquets'),
    ]

    SALARY_BY_DEPARTMENT = {
        'Maintenance': 45000,
        'Kitchen': 50000,
        'Housekeeping': 30000,
        'Banquets': 60000,
    }

    id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='staff_photos/', blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    address = models.TextField(blank=True)
    contact_number = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    salary = models.PositiveIntegerField(blank=True, null=True)
    grama_certificate = models.FileField(upload_to='staff_docs/', blank=True, null=True)
    police_report = models.FileField(upload_to='staff_docs/', blank=True, null=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.salary = self.SALARY_BY_DEPARTMENT.get(self.department, 0)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.department})"


class UserSettings(models.Model):
    username = models.CharField(max_length=150, unique=True)
    language = models.CharField(max_length=20, default='English')
    theme = models.CharField(max_length=20, default='Light')
    notifications = models.BooleanField(default=True)

    def __str__(self):
        return self.username
