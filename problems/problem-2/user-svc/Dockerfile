FROM python:3.12-slim

WORKDIR /app

# Copy requirements and install
COPY ./user-svc/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy all code
COPY ./user-svc /app

# Expose port 8000
EXPOSE 8000

# Start FastAPI
# Since main.py is inside /app/app, we use 'app.main:app'
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
