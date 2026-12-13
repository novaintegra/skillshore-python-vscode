# Lección 19: depurar

Usas el depurador de VS Code: puntos de interrupción, paso a paso, variables y pila de llamadas. Abre `buggy.py`, pon un punto rojo junto a una línea y pulsa F5. `vscode/launch.json` es una configuración de ejemplo (cópiala a `.vscode/launch.json`).

```bash
python 19-debugging/fixed.py
```

## Para practicar

1. Encuentra los dos errores de `buggy.py` con el depurador, sin leer `fixed.py`.
2. Usa un punto de interrupción condicional (clic derecho en el punto rojo) para detenerte solo cuando `v == 30`.

## Atajos del depurador en VS Code

| Tecla | Acción |
| --- | --- |
| F5 | Iniciar / continuar |
| F10 | Siguiente línea (sin entrar a funciones) |
| F11 | Entrar a la función |
| Shift+F11 | Salir de la función |
| Shift+F5 | Detener |
