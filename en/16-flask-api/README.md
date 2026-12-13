# Lesson 16: API with Flask

You build an API with GET and POST routes, parameters, validation and HTTP status codes, and test it with Flask's test client. To use it: `python 16-flask-api/app.py` and open http://127.0.0.1:5001/products. (We use port 5001 because on Mac port 5000 is often taken by AirPlay.)

```bash
pytest 16-flask-api
```

## Practice

1. Add the `DELETE /products/<id>` route with its test.
2. Add a `?name=` filter that searches by part of the name.
