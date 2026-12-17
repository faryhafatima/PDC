"""Celery task definition (helper file, imported by 05_celery_add_main.py).
Real-world use: Celery runs background jobs such as sending emails, making invoices or resizing photos.
This example uses a simple add() so the idea is easy to follow.
Needs RabbitMQ running first. Start the worker from inside the Chapter6 folder:
    celery -A add_task worker --loglevel=info
"""
from celery import Celery

app = Celery("add_task", broker="amqp://guest@localhost//")


@app.task
def add(x, y):
    return x + y
