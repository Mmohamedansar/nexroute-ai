
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from fleet.models import Vehicle
from .models import GPSLocation
from .serializers import GPSLocationSerializer


class GPSLocationViewSet(viewsets.ModelViewSet):
    serializer_class = GPSLocationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = GPSLocation.objects.select_related(
            "vehicle", "shipment"
        ).all()

        vehicle_id = self.request.query_params.get("vehicle")
        if vehicle_id:
            queryset = queryset.filter(vehicle_id=vehicle_id)

        shipment_id = self.request.query_params.get("shipment")
        if shipment_id:
            queryset = queryset.filter(shipment_id=shipment_id)

        return queryset

    def perform_create(self, serializer):
        location = serializer.save()

        vehicle = location.vehicle
        vehicle.current_latitude = location.latitude
        vehicle.current_longitude = location.longitude
        vehicle.last_location_update = timezone.now()
        vehicle.save(
            update_fields=[
                "current_latitude",
                "current_longitude",
                "last_location_update",
            ]
        )

        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "vehicle_tracking",
            {
                "type": "vehicle.location.update",
                "data": {
                    "type": "vehicle_location_update",
                    "vehicle_id": vehicle.id,
                    "registration_number": vehicle.registration_number,
                    "latitude": float(location.latitude),
                    "longitude": float(location.longitude),
                    "speed_kmh": (
                        float(location.speed_kmh)
                        if location.speed_kmh is not None
                        else None
                    ),
                    "recorded_at": location.recorded_at.isoformat(),
                },
            },
        )
