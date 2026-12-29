import os

from celery import Celery

broker = os.getenv("CELERY_BROKER_URL", os.getenv("REDIS_URL", "redis://localhost:6379/0"))
backend = os.getenv("CELERY_RESULT_BACKEND", broker)
celery_app = Celery("agentmesh-engine", broker=broker, backend=backend)
celery_app.conf.task_serializer = "json"
celery_app.conf.result_serializer = "json"
celery_app.conf.accept_content = ["json"]


@celery_app.task
def health_task():
    return {"status": "ok"}
