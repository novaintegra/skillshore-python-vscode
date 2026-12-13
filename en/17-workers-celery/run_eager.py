# Runs the Celery tasks WITHOUT a broker or worker ("eager" mode): useful for learning and testing.
from tasks import app, add, send_receipt

app.conf.task_always_eager = True
app.conf.task_store_eager_result = False

result = add.delay(2, 3)                       # .delay() enqueues; in eager mode it runs right away
print(result.get())
print(send_receipt.delay(42).get())
