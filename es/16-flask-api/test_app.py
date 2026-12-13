# Pruebas de la API sin levantar un servidor, con el cliente de pruebas de Flask
import pytest
from app import app


@pytest.fixture()
def client():
    return app.test_client()


def test_list_products(client):
    response = client.get("/products")
    assert response.status_code == 200
    assert len(response.get_json()) >= 2


def test_filter_by_price(client):
    names = [p["name"] for p in client.get("/products?max_price=5000").get_json()]
    assert names == ["Espresso"]


def test_not_found(client):
    assert client.get("/products/999").status_code == 404


def test_create_and_validate(client):
    created = client.post("/products", json={"name": "Brownie", "price": 5500})
    assert created.status_code == 201
    assert created.get_json()["name"] == "Brownie"
    assert client.post("/products", json={"name": "Broken", "price": -1}).status_code == 400
