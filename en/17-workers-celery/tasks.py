# Celery tasks. The same concepts as main.py, but with a broker (Redis) and workers in separate processes.
import os
from celery import Celery

BROKER = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")

app = Celery("shop", broker=BROKER, backend=BACKEND)


@app.task(bind=True, max_retries=3, default_retry_delay=5)
def send_receipt(self, order_id: int) -> str:
    try:
        # The real work would go here (send an email, build a PDF)
        return f"receipt-{order_id}"
    except Exception as error:                 # retry if something fails
        raise self.retry(exc=error)


@app.task
def add(x: int, y: int) -> int:
    return x + y
