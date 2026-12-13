# Pruebas con pytest: cada función que empieza con test_ es una prueba.
import pytest
from shop import Cart, add_vat, apply_discount


def test_add_vat_default_rate():
    assert add_vat(1000) == 1190


def test_add_vat_rejects_negative_price():
    with pytest.raises(ValueError):
        add_vat(-1)


@pytest.mark.parametrize("price, percent, expected", [
    (1000, 0, 1000),
    (1000, 10, 900),
    (1000, 100, 0),
])
def test_apply_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected


def test_apply_discount_rejects_invalid_percent():
    with pytest.raises(ValueError):
        apply_discount(1000, 150)


@pytest.fixture()
def cart():
    c = Cart()
    c.add("Latte", 6500, 2)
    c.add("Mug", 25000)
    return c


def test_cart_total(cart):
    assert cart.total() == 38000


def test_cart_rejects_zero_quantity(cart):
    with pytest.raises(ValueError):
        cart.add("Latte", 6500, 0)
