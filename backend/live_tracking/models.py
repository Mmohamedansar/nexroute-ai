
from django.db import models


class GPSLocation(models.Model):
    vehicle = models.ForeignKey(
        "fleet.Vehicle",
        on_delete=models.CASCADE,
        related_name="gps_locations",
    )

    shipment = models.ForeignKey(
        "shipments.Shipment",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="gps_locations",
    )

    latitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )
    longitude = models.DecimalField(
        max_digits=9, decimal_places=6
    )

    speed_kmh = models.DecimalField(
        max_digits=6, decimal_places=2,
        null=True, blank=True,
    )

    recorded_at = models.DateTimeField(db_index=True)
    received_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-recorded_at"]
        indexes = [
            models.Index(
                fields=["vehicle", "-recorded_at"],
                name="gps_vehicle_time_idx",
            ),
        ]

    def __str__(self):
        return (
            f"{self.vehicle.registration_number} "
            f"at {self.recorded_at}"
        )
