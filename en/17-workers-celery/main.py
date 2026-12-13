# Lesson 17: workers. First the idea, with the standard library (ready to run)
# A worker takes tasks from a queue and processes them separately from whoever requested them.
import queue
import threading
import time

tasks: "queue.Queue[int | None]" = queue.Queue()
results: list[str] = []
lock = threading.Lock()


def worker(worker_id: int) -> None:
    while True:
        order_id = tasks.get()
        if order_id is None:                   # stop signal
            tasks.task_done()
            break
        time.sleep(0.05)                       # simulates slow work (sending an email, building a PDF)
        with lock:
            results.append(f"order {order_id} processed by worker {worker_id}")
        tasks.task_done()


threads = [threading.Thread(target=worker, args=(i,)) for i in (1, 2, 3)]
for t in threads:
    t.start()

for order_id in range(1, 8):                   # the requester just enqueues and moves on
    tasks.put(order_id)

for _ in threads:
    tasks.put(None)
tasks.join()
for t in threads:
    t.join()

print(len(results), "tasks processed")
print(sorted(r.split(" por ")[0].split(" processed")[0] for r in results))
