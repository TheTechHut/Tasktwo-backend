from celery import Celery
from dotenv import load_dotenv # type: ignore
import os

load_dotenv()

celery = Celery(
    "worker",
    broker="redis://localhost:6379/0",   # Redis is used as the message broker
    backend="redis://localhost:6379/0"
)

celery.conf.update(
    task_serializer='json',
    result_serializer='json',
    accept_content=['json']
)
