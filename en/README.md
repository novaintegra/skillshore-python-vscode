# Python in VS Code, from scratch

> 🎬 You can find the videos of the course “Python from scratch” at [Skillshore.co](https://skillshore.co/en/courses/python/1).

Twenty hands-on lessons, each in its own folder with a `main.py` (or its own files) and a `README.md` with exercises.

## Setup

### 1. Install Python and VS Code (if you do not have them yet)

There are two step-by-step video playlists for **Windows and Mac**. Watch them before starting the course:

- [How to install Python on Windows and Mac](https://www.youtube.com/playlist?list=PLFM6N-XqkkqI) (6 videos, in Spanish)
- [How to install Visual Studio Code on Windows and Mac](https://www.youtube.com/playlist?list=PLU8wYCdCjU5A) (5 videos, in Spanish)

Then, in VS Code, install the **Python** extension. The “Python from scratch” video course (covering the basics and object-oriented programming, lessons 1 to 10) is in [this YouTube playlist](https://www.youtube.com/watch?v=-0aRUeDl0-w&list=PLIajve9BfJuE) and at [skillshore.co/en/courses/python/1](https://skillshore.co/en/courses/python/1). The videos are in Spanish. The remaining lessons (pandas, charts, databases, Flask…) are extra practice.

### 2. Create the virtual environment and install the libraries

Open VS Code's terminal (Terminal → New Terminal) in this folder.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell says script execution is disabled, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and activate the environment again.

**Mac (Terminal):**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Mac use `python3` to create the environment. With the environment active (you will see `(.venv)` at the start of the line) `python` works the same on Windows and Mac.

### 3. Pick the interpreter

In VS Code: command palette → *Python: Select Interpreter* → the one in `.venv`.

Run each lesson **from this folder**, with the environment active, for example `python 01-variables-print-input/main.py`. The lesson commands are the same on Windows and Mac.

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
