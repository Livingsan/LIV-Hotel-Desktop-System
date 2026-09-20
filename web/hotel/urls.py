from django.urls import path
from . import views

app_name = 'hotel'

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('packages/', views.package_list, name='package_list'),
    path('packages/<str:pk>/', views.package_detail, name='package_detail'),
    path('reservations/', views.reservation_list, name='reservation_list'),
    path('reservations/create/', views.reservation_create, name='reservation_create'),
    path('reservations/<str:pk>/edit/', views.reservation_edit, name='reservation_edit'),
    path('reservations/<str:pk>/cancel/', views.reservation_cancel, name='reservation_cancel'),
    path('settings/', views.user_settings, name='settings'),
]
