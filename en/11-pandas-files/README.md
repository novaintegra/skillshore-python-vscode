# Lesson 11: pandas

You load `sales.csv` and `sales.xlsx`, create columns, filter, group, build a pivot table and save the result.

```bash
python 11-pandas-files/main.py
```

## Practice

1. Compute total sales by month (hint: `sales['date'].dt.to_period('M')`).
2. Show the 3 days with the highest sales.
