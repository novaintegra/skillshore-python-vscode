# Lección 16: una API con Flask
from flask import Flask, jsonify, request

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Espresso", "price": 4500},
    {"id": 2, "name": "Latte", "price": 6500},
]


@app.get("/products")
def list_products():
    max_price = request.args.get("max_price", type=float)         # /products?max_price=5000
    items = [p for p in PRODUCTS if max_price is None or p["price"] <= max_price]
    return jsonify(items)


@app.get("/products/<int:product_id>")
def get_product(product_id: int):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return jsonify(p)
    return jsonify({"error": "Producto no encontrado"}), 404


@app.post("/products")
def create_product():
    data = request.get_json(silent=True) or {}
    if not data.get("name") or not isinstance(data.get("price"), (int, float)) or data["price"] < 0:
        return jsonify({"error": "Se necesita name y un price válido"}), 400
    product = {"id": max(p["id"] for p in PRODUCTS) + 1, "name": data["name"], "price": data["price"]}
    PRODUCTS.append(product)
    return jsonify(product), 201


if __name__ == "__main__":
    app.run(debug=True, port=5000)      # debug=True solo en tu computador, nunca en producción
