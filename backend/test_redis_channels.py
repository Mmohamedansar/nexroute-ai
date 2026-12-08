
import os
import asyncio
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from channels.layers import get_channel_layer


async def main():
    layer = get_channel_layer()

    print("Channel layer:", layer)

    channel = await layer.new_channel("diagnostic")
    print("Channel created:", channel)

    await layer.group_add("diagnostic_group", channel)
    print("Group add succeeded")

    await layer.group_send(
        "diagnostic_group",
        {
            "type": "diagnostic.message",
            "text": "Redis is working",
        },
    )
    print("Group send succeeded")

    message = await asyncio.wait_for(
        layer.receive(channel),
        timeout=10,
    )
    print("Received:", message)

    await layer.group_discard("diagnostic_group", channel)


asyncio.run(main())
