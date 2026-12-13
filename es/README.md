# Python en VS Code, desde cero

> 🎬 Los videos del curso «Python desde cero» los encuentras en [Skillshore.co](https://skillshore.co/cursos/python/1).

Veinte lecciones prácticas, cada una en su carpeta con un `main.py` (o archivos propios) y un `README.md` con ejercicios.

## Preparación

### 1. Instala Python y VS Code (si aún no los tienes)

Tienes dos listas de videos, paso a paso, para **Windows y Mac**. Mírala antes de empezar el curso:

- [Cómo instalar Python en Windows y Mac](https://www.youtube.com/playlist?list=PLFM6N-XqkkqI) (6 videos)
- [Cómo instalar Visual Studio Code en Windows y Mac](https://www.youtube.com/playlist?list=PLU8wYCdCjU5A) (5 videos)

Después, en VS Code, instala la extensión de **Python**. El curso en video «Python desde cero» (que cubre los fundamentos y la programación orientada a objetos, lecciones 1 a 10) está en [esta lista de YouTube](https://www.youtube.com/watch?v=-0aRUeDl0-w&list=PLIajve9BfJuE) y en [skillshore.co/cursos/python/1](https://skillshore.co/cursos/python/1). El resto de las lecciones (pandas, gráficos, bases de datos, Flask…) son práctica adicional.

### 2. Crea el entorno virtual e instala las librerías

Abre la terminal de VS Code (Terminal → Nuevo terminal) en esta carpeta.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si PowerShell dice que la ejecución de scripts está deshabilitada, ejecuta una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a activar el entorno.

**Mac (Terminal):**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

En Mac usa `python3` para crear el entorno. Con el entorno activado (verás `(.venv)` al inicio de la línea) `python` funciona igual en Windows y en Mac.

### 3. Elige el intérprete

En VS Code: paleta de comandos → *Python: Select Interpreter* → el de `.venv`.

Ejecuta cada lección **desde esta carpeta**, con el entorno activado, por ejemplo `python 01-variables-print-input/main.py`. Los comandos de las lecciones son iguales en Windows y en Mac.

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
