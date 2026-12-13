# Lección 16: API con Flask

Creas una API con rutas GET y POST, parámetros, validación y códigos HTTP, y la pruebas con el cliente de pruebas de Flask. Para usarla: `python 16-flask-api/app.py` y abre http://127.0.0.1:5001/products. (Usamos el puerto 5001 porque en Mac el 5000 suele estar ocupado por AirPlay.)

```bash
pytest 16-flask-api
```

## Para practicar

1. Agrega la ruta `DELETE /products/<id>` con su prueba.
2. Agrega un filtro `?name=` que busque por parte del nombre.
