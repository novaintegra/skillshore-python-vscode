# Lección 11: pandas

Cargas `sales.csv` y `sales.xlsx`, creas columnas, filtras, agrupas, haces una tabla dinámica y guardas el resultado.

```bash
python 11-pandas-files/main.py
```

## Para practicar

1. Calcula las ventas totales por mes (pista: `sales['date'].dt.to_period('M')`).
2. Muestra los 3 días con más ventas.
