
from django.contrib import admin

from .models import Shipment, ShipmentEvent


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "tracking_number",
        "origin",
        "destination",
        "status",
        "expected_delivery",
    )
    list_filter = ("status", "created_at")
    search_fields = ("tracking_number", "origin", "destination")
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(ShipmentEvent)
class ShipmentEventAdmin(admin.ModelAdmin):
    list_display = (
        "shipment",
        "event_type",
        "occurred_at",
    )
    list_filter = ("event_type",)
    search_fields = ("shipment__tracking_number",)
