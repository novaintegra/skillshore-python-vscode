# Lección 17: workers. Primero la idea, con la librería estándar (listo para ejecutar)
# Un worker toma tareas de una cola y las procesa aparte de quien las pidió.
import queue
import threading
import time

tasks: "queue.Queue[int | None]" = queue.Queue()
results: list[str] = []
lock = threading.Lock()


def worker(worker_id: int) -> None:
    while True:
        order_id = tasks.get()
        if order_id is None:                   # señal de parada
            tasks.task_done()
            break
        time.sleep(0.05)                       # simula un trabajo lento (enviar un correo, generar un PDF)
        with lock:
            results.append(f"pedido {order_id} procesado por worker {worker_id}")
        tasks.task_done()


threads = [threading.Thread(target=worker, args=(i,)) for i in (1, 2, 3)]
for t in threads:
    t.start()

for order_id in range(1, 8):                   # quien pide solo encola y sigue
    tasks.put(order_id)

for _ in threads:
    tasks.put(None)
tasks.join()
for t in threads:
    t.join()

print(len(results), "tareas procesadas")
print(sorted(r.split(" por ")[0].split(" processed")[0] for r in results))
