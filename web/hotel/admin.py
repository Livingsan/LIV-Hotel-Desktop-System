from django.contrib import admin
from .models import Package, Reservation, Staff, UserSettings

admin.site.register(Package)
admin.site.register(Reservation)
admin.site.register(Staff)
admin.site.register(UserSettings)
