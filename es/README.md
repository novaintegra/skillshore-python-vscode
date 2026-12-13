# Python en VS Code, desde cero

> 🎬 Los videos del curso «Python desde cero» los encuentras en [Skillshore.co](https://skillshore.co/cursos#python).

Veinte lecciones prácticas, cada una en su carpeta con un `main.py` (o archivos propios) y un `README.md` con ejercicios.

## Preparación

1. Instala Python 3.11 o superior y [VS Code](https://code.visualstudio.com) con la extensión de Python.
2. Crea el entorno virtual e instala las librerías (desde esta carpeta):

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate        Mac/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

3. En VS Code: paleta de comandos → *Python: Select Interpreter* → el de `.venv`.

Ejecuta cada lección **desde esta carpeta**, por ejemplo `python 01-variables-print-input/main.py`.

## Lecciones

| # | Tema |
| --- | --- |
| 01 | [Variables, print e input](01-variables-print-input) |
| 02 | [Tipos de datos](02-types) |
| 03 | [Listas](03-lists) |
| 04 | [Diccionarios](04-dicts) |
| 05 | [Conjuntos](05-sets) |
| 06 | [Tuplas](06-tuples) |
| 07 | [Funciones](07-functions) |
| 08 | [Clases y métodos (POO)](08-oop-classes-methods) |
| 09 | [Encapsulación](09-encapsulation) |
| 10 | [Herencia](10-inheritance) |
| 11 | [pandas: CSV, Excel](11-pandas-files) |
| 12 | [matplotlib](12-matplotlib) |
| 13 | [seaborn](13-seaborn) |
| 14 | [Web scraping](14-webscraping) |
| 15 | [Bases de datos: SQLite, MySQL, SQL Server](15-databases) |
| 16 | [Flask: API](16-flask-api) |
| 17 | [Workers y Celery](17-workers-celery) |
| 18 | [Cuadernos (notebooks)](18-notebooks) |
| 19 | [Depurar](19-debugging) |
| 20 | [Pruebas con pytest](20-testing) |

## Qué se probó

Todas las lecciones se ejecutaron en Python 3.13 (Linux): scripts, pruebas con pytest y el cuaderno. **No se probaron** contra servidores reales: los ejemplos de MySQL y SQL Server (lección 15), los workers reales de Celery con Redis (lección 17) ni el scraping de un sitio real (lección 14). Los datos de `data/` son inventados.
