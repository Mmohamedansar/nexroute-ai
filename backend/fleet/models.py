
from django.db import models


class Vehicle(models.Model):
    class Status(models.TextChoices):
        AVAILABLE = "AVAILABLE", "Available"
        ASSIGNED = "ASSIGNED", "Assigned"
        ON_ROUTE = "ON_ROUTE", "On Route"
        MAINTENANCE = "MAINTENANCE", "Maintenance"
        OFFLINE = "OFFLINE", "Offline"

    registration_number = models.CharField(
        max_length=30, unique=True
    )
    vehicle_type = models.CharField(max_length=100)
    capacity_kg = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.AVAILABLE,
        db_index=True,
    )

    current_latitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        null=True, blank=True,
    )
    current_longitude = models.DecimalField(
        max_digits=9, decimal_places=6,
        null=True, blank=True,
    )

    last_location_update = models.DateTimeField(
        null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["registration_number"]

    def __str__(self):
        return self.registration_number
