
from django.contrib import admin

from .models import GPSLocation


@admin.register(GPSLocation)
class GPSLocationAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "shipment",
        "latitude",
        "longitude",
        "recorded_at",
    )
    list_filter = ("recorded_at",)
    search_fields = ("vehicle__registration_number",)
