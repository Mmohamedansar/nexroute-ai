
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated

from .models import Shipment, ShipmentEvent
from .serializers import ShipmentSerializer


class ShipmentViewSet(viewsets.ModelViewSet):
    queryset = Shipment.objects.all()
    serializer_class = ShipmentSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "tracking_number"
    lookup_value_regex = r"[^/]+"

    def perform_create(self, serializer):
        shipment = serializer.save()

        ShipmentEvent.objects.create(
            shipment=shipment,
            event_type="SHIPMENT_CREATED",
            description="Shipment registered in NexRoute AI",
            occurred_at=timezone.now(),
        )

    @action(detail=True, methods=["post"])
    def update_status(self, request, tracking_number=None):
        shipment = self.get_object()
        new_status = request.data.get("status")

        allowed = dict(Shipment.Status.choices)
        if new_status not in allowed:
            raise ValidationError({
                "status": "Provide a valid shipment status."
            })

        if shipment.status == Shipment.Status.DELIVERED:
            raise ValidationError(
                "A delivered shipment cannot be updated."
            )

        old_status = shipment.status

        if new_status == Shipment.Status.DELIVERED:
            shipment.delivered_at = timezone.now()

        shipment.status = new_status
        shipment.save()

        ShipmentEvent.objects.create(
            shipment=shipment,
            event_type="STATUS_CHANGED",
            description=f"{old_status} -> {new_status}",
            metadata={
                "old_status": old_status,
                "new_status": new_status,
            },
            occurred_at=timezone.now(),
        )

        return self.retrieve(request, tracking_number)
