from django.contrib import admin
from .models import Vehicle, Measurement

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('name', 'plate')
    search_fields = ('name', 'plate')

@admin.register(Measurement)
class MeasurementAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'timestamp', 'temperature', 'fuel_level', 'km_traveled')
    list_filter = ('vehicle', 'timestamp')
