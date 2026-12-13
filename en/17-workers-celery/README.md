# Lesson 17: workers and Celery

`main.py` shows the queue and workers idea with the standard library. `tasks.py` defines Celery tasks and `run_eager.py` runs them without a broker. To use real workers you need Redis (see below).

```bash
python 17-workers-celery/main.py
cd 17-workers-celery && python run_eager.py
```

## Practice

1. Change the number of workers in `main.py` and watch how work is shared out.
2. Write a Celery task that computes an order's total.

## With real workers (not tested in this repository)

You need a Redis server (for example with Docker: `docker run -p 6379:6379 redis`). In two terminals, inside this folder:

```bash
celery -A tasks worker --loglevel=info          # Windows: add --pool=solo
python -c "from tasks import add; print(add.delay(2, 3).get(timeout=10))"
```
