
import uuid

from django.db import models


class Shipment(models.Model):
    class Status(models.TextChoices):
        CREATED = "CREATED", "Created"
        PICKED_UP = "PICKED_UP", "Picked Up"
        IN_TRANSIT = "IN_TRANSIT", "In Transit"
        DELAYED = "DELAYED", "Delayed"
        OUT_FOR_DELIVERY = "OUT_FOR_DELIVERY", "Out for Delivery"
        DELIVERED = "DELIVERED", "Delivered"
        CANCELLED = "CANCELLED", "Cancelled"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    tracking_number = models.CharField(
        max_length=30,
        unique=True,
        db_index=True,
    )

    description = models.CharField(max_length=255, blank=True)

    origin = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)

    origin_latitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )
    origin_longitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )
    destination_latitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )
    destination_longitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )

    status = models.CharField(
        max_length=25,
        choices=Status.choices,
        default=Status.CREATED,
        db_index=True,
    )

    expected_delivery = models.DateTimeField(
        null=True, blank=True
    )
    delivered_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.tracking_number


class ShipmentEvent(models.Model):
    shipment = models.ForeignKey(
        Shipment,
        on_delete=models.CASCADE,
        related_name="events",
    )

    event_type = models.CharField(max_length=50, db_index=True)
    description = models.TextField(blank=True)

    metadata = models.JSONField(default=dict, blank=True)

    occurred_at = models.DateTimeField(db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-occurred_at"]

    def __str__(self):
        return (
            f"{self.shipment.tracking_number} - "
            f"{self.event_type}"
        )

