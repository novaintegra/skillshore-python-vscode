# Lección 18: cuadernos (notebooks)

`sales_analysis.ipynb` es un cuaderno de Jupyter listo para abrir en VS Code (instala la extensión Jupyter). `analysis.py` muestra lo mismo como archivo `.py` con celdas `# %%`. Ejecuta el cuaderno completo sin abrirlo con la línea de abajo.

```bash
jupyter nbconvert --to notebook --execute 18-notebooks/sales_analysis.ipynb --output-dir output
```

## Para practicar

1. Agrega una celda con el producto más vendido.
2. Exporta el cuaderno a HTML: `jupyter nbconvert --to html`.
