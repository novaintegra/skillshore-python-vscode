# La versión corregida de buggy.py, con registro (logging) en lugar de print.
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger(__name__)


def average(values):
    if not values:
        raise ValueError("La lista no puede estar vacía")
    result = sum(values) / len(values)
    log.info("average of %s = %s", values, result)
    return result


def discount(price, percent):
    result = price - price * percent / 100
    log.info("discount %s%% on %s = %s", percent, price, result)
    return result


print(average([10, 20, 30]))
print(discount(1000, 10))

try:
    average([])
except ValueError as error:
    log.error("Error controlado: %s", error)
