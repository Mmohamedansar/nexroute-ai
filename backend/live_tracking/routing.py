
from django.urls import path
from .consumers import VehicleTrackingConsumer

websocket_urlpatterns = [
    path(
        "ws/tracking/vehicles/",
        VehicleTrackingConsumer.as_asgi(),
    ),
]
