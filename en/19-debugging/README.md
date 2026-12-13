# Lesson 19: debugging

You use the VS Code debugger: breakpoints, stepping, variables and the call stack. Open `buggy.py`, click next to a line to set a red dot and press F5. `vscode/launch.json` is a sample configuration (copy it to `.vscode/launch.json`).

```bash
python 19-debugging/fixed.py
```

## Practice

1. Find the two bugs in `buggy.py` with the debugger, without reading `fixed.py`.
2. Use a conditional breakpoint (right-click the red dot) to stop only when `v == 30`.

## VS Code debugger shortcuts

| Key | Action |
| --- | --- |
| F5 | Start / continue |
| F10 | Step over |
| F11 | Step into |
| Shift+F11 | Step out |
| Shift+F5 | Stop |
