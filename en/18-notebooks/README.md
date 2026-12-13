# Lesson 18: notebooks

`sales_analysis.ipynb` is a Jupyter notebook ready to open in VS Code (install the Jupyter extension). `analysis.py` shows the same as a `.py` file with `# %%` cells. Run the whole notebook without opening it with the line below.

```bash
jupyter nbconvert --to notebook --execute 18-notebooks/sales_analysis.ipynb --output-dir output
```

## Practice

1. Add a cell with the best-selling product.
2. Export the notebook to HTML: `jupyter nbconvert --to html`.
