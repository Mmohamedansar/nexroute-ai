
from rest_framework import serializers
from .models import GPSLocation


class GPSLocationSerializer(serializers.ModelSerializer):
    vehicle_registration = serializers.CharField(
        source="vehicle.registration_number",
        read_only=True,
    )
    shipment_tracking_number = serializers.CharField(
        source="shipment.tracking_number",
        read_only=True,
        allow_null=True,
    )

    class Meta:
        model = GPSLocation
        fields = [
            "id",
            "vehicle",
            "vehicle_registration",
            "shipment",
            "shipment_tracking_number",
            "latitude",
            "longitude",
            "speed_kmh",
            "recorded_at",
            "received_at",
        ]
        read_only_fields = ["id", "received_at"]
