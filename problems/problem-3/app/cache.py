import redis.asyncio as aioredis

redis_client = None

async def init_redis():
    global redis_client
    if redis_client is None:
        redis_client = aioredis.from_url(
            "redis://localhost:6379", decode_responses=True
        )
    return redis_client

async def get_cache():
    global redis_client
    if redis_client is None:
        redis_client = await init_redis()
    return redis_client
