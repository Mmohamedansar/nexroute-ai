
import json
from channels.generic.websocket import AsyncJsonWebsocketConsumer


class VehicleTrackingConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.group_name = "vehicle_tracking"
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name,
        )
        await self.accept()

        await self.send_json({
            "type": "connection_established",
            "message": "Connected to NexRoute AI live vehicle tracking.",
        })

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name,
        )

    async def vehicle_location_update(self, event):
        await self.send_json(event["data"])
