# Lección 17: workers y Celery

`main.py` muestra la idea de cola y workers con la librería estándar. `tasks.py` define tareas de Celery y `run_eager.py` las ejecuta sin broker. Para usar workers reales necesitas Redis (ver abajo).

```bash
python 17-workers-celery/main.py
cd 17-workers-celery && python run_eager.py
```

## Para practicar

1. Cambia el número de workers de `main.py` y observa el reparto.
2. Escribe una tarea de Celery que calcule el total de un pedido.

## Con workers reales (sin probar en este repositorio)

Necesitas un servidor Redis (por ejemplo con Docker: `docker run -p 6379:6379 redis`). En dos terminales, dentro de esta carpeta:

```bash
celery -A tasks worker --loglevel=info          # Windows: agrega --pool=solo
python -c "from tasks import add; print(add.delay(2, 3).get(timeout=10))"
```
