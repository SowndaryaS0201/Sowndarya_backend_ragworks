import aioredis
import asyncio
import json

REDIS_URL = "redis://localhost:6379"
CHANNEL = "product-events"

async def publish_product_event(event: dict):
    redis = await aioredis.from_url(REDIS_URL)
    await redis.publish(CHANNEL, json.dumps(event))
    await redis.close()

async def subscribe_product_events():
    redis = await aioredis.from_url(REDIS_URL)
    pubsub = redis.pubsub()
    await pubsub.subscribe(CHANNEL)
    async for message in pubsub.listen():
        if message['type'] == 'message':
            data = json.loads(message['data'])
            print("Received event:", data)
