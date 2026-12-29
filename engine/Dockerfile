FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --default-timeout=300 --retries=10 --no-cache-dir \
    --index-url https://download.pytorch.org/whl/cpu 'torch==2.7.1+cpu'
RUN pip install --default-timeout=300 --retries=10 --no-cache-dir -r requirements.txt
COPY app ./app
CMD ["celery", "-A", "app.workers.celery_app", "worker", "--loglevel=INFO"]
