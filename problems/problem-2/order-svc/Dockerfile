FROM python:3.11-slim

WORKDIR /app

COPY ./common/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY ./order-svc/app /app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]


