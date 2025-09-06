import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:password@localhost:5432/perf_db")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
