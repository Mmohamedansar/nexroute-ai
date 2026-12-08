
import os
import django
import asyncio

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from channels.layers import get_channel_layer

async def main():
    layer = get_channel_layer()

    await layer.group_send(
        "vehicle_tracking",
        {
            "type": "vehicle.location.update",
            "data": {
                "type": "vehicle_location_update",
                "vehicle_id": 1,
                "registration_number": "TEST-001",
                "latitude": 13.0827,
                "longitude": 80.2707,
                "speed_kmh": 42.5,
            },
        },
    )

    print("Test GPS update sent to the vehicle_tracking group.")

asyncio.run(main())