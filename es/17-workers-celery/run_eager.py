# Ejecuta las tareas de Celery SIN broker ni worker (modo "eager"): sirve para aprender y para probar.
from tasks import app, add, send_receipt

app.conf.task_always_eager = True
app.conf.task_store_eager_result = False

result = add.delay(2, 3)                       # .delay() encola; en modo eager se ejecuta enseguida
print(result.get())
print(send_receipt.delay(42).get())
