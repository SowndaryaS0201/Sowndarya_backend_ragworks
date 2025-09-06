# Problem 1 - Task Manager API

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run docker (Postgres + pgAdmin)
docker-compose up -d

# Run FastAPI
uvicorn app.main:app --reload
