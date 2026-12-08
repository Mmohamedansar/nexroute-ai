
import asyncio
import json
import websockets


async def main():
    uri = "ws://127.0.0.1:8000/ws/tracking/vehicles/"

    async with websockets.connect(uri) as websocket:
        print("Connected to NexRoute AI!")

        message = await asyncio.wait_for(
            websocket.recv(),
            timeout=10,
        )
        print("Server message:", json.loads(message))

        print("Waiting for live GPS updates...")
        message = await asyncio.wait_for(
            websocket.recv(),
            timeout=60,
        )
        print("GPS update:", json.loads(message))


asyncio.run(main())
