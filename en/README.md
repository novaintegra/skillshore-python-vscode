# Python in VS Code, from scratch

> 🎬 You can find the videos of the course “Python from scratch” at [Skillshore.co](https://skillshore.co/en/courses#python).

Twenty hands-on lessons, each in its own folder with a `main.py` (or its own files) and a `README.md` with exercises.

## Setup

1. Install Python 3.11 or later and [VS Code](https://code.visualstudio.com) with the Python extension.
2. Create the virtual environment and install the libraries (from this folder):

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate        Mac/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

3. In VS Code: command palette → *Python: Select Interpreter* → the one in `.venv`.

Run each lesson **from this folder**, for example `python 01-variables-print-input/main.py`.

## Lessons

| # | Topic |
| --- | --- |
| 01 | [Variables, print and input](01-variables-print-input) |
| 02 | [Data types](02-types) |
| 03 | [Lists](03-lists) |
| 04 | [Dictionaries](04-dicts) |
| 05 | [Sets](05-sets) |
| 06 | [Tuples](06-tuples) |
| 07 | [Functions](07-functions) |
| 08 | [Classes and methods (OOP)](08-oop-classes-methods) |
| 09 | [Encapsulation](09-encapsulation) |
| 10 | [Inheritance](10-inheritance) |
| 11 | [pandas: CSV, Excel](11-pandas-files) |
| 12 | [matplotlib](12-matplotlib) |
| 13 | [seaborn](13-seaborn) |
| 14 | [Web scraping](14-webscraping) |
| 15 | [Databases: SQLite, MySQL, SQL Server](15-databases) |
| 16 | [Flask: API](16-flask-api) |
| 17 | [Workers y Celery](17-workers-celery) |
| 18 | [Notebooks](18-notebooks) |
| 19 | [Debugging](19-debugging) |
| 20 | [Testing with pytest](20-testing) |

## What was tested

All lessons were run on Python 3.13 (Linux): scripts, pytest tests and the notebook. These were **not tested** against real servers: the MySQL and SQL Server examples (lesson 15), real Celery workers with Redis (lesson 17) and scraping a real site (lesson 14). The data in `data/` is made up.
