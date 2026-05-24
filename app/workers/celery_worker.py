from celery import Celery

celery = Celery(
    "instagram_agent",
    broker="redis://redis:6379/0"
)
