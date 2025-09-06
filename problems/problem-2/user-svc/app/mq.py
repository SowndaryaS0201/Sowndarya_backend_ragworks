# redis_client.py

import asyncio                   # Needed for async operations
import redis.asyncio as aioredis  # Async Redis client

# Create Redis client
redis_client = None

async def get_redis_client():
    global redis_client
    if redis_client is None:
        redis_client = aioredis.Redis(
            host="redis",      # Must match the Redis service name in docker-compose
            port=6379,
        )
    return redis_client

# Async function to publish messages to a channel
async def publish_message(channel: str, message: str):
    client = await get_redis_client()
    await client.publish(channel, message)

# Async function to subscribe to a channel
async def subscribe(channel: str):
    client = await get_redis_client()
    pubsub = client.pubsub()
    await pubsub.subscribe(channel)
    return pubsub

# Example usage
async def main():
    try:
        # Example: subscribe to a channel
        pubsub = await subscribe("test_channel")

        # Example: listen to messages
        async for message in pubsub.listen():
            print(f"Received: {message['data']}")

        # Example: publish a message
        await publish_message("test_channel", "Hello Redis!")
    finally:
        if redis_client is not None:
            await redis_client.close()

# Run example if script is executed directly
if __name__ == "__main__":
    asyncio.run(main())
