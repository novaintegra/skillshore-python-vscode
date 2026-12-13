# Tareas de Celery. Los mismos conceptos que main.py, pero con un broker (Redis) y workers en procesos aparte.
import os
from celery import Celery

BROKER = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")

app = Celery("shop", broker=BROKER, backend=BACKEND)


@app.task(bind=True, max_retries=3, default_retry_delay=5)
def send_receipt(self, order_id: int) -> str:
    try:
        # Aquí iría el trabajo real (enviar un correo, generar un PDF)
        return f"receipt-{order_id}"
    except Exception as error:                 # reintenta si algo falla
        raise self.retry(exc=error)


@app.task
def add(x: int, y: int) -> int:
    return x + y
