# Chapter 2 — Setup troubleshooting notes

The printed chapter installs three things: Python 3.13 (through uv),
uv itself, and VS Code. Installer buttons change often, so the screens
live here as text you can search. If your screen differs slightly from
the book, check here before assuming you did something wrong.

## Every operating system

- **"uv: command not found" right after installing.** Close the
  terminal completely and open a fresh one. A new terminal picks up the
  updated list of places your computer looks for commands. This is the
  single most common reason a correct install looks broken.
- **Python version is not 3.13.** Run `uv python install 3.13`, then
  create the project with `uv init dinner-table --python 3.13`. Inside
  the project, `uv run python --version` should print a 3.13.x version.
- **`Inside .venv: False` in the health check.** You are probably
  running the system Python instead of the project one. Always run
  through uv inside the project folder: `uv run python guest_count.py`.
- **WARN from the health checker.** Read the two lines above the WARN:
  they say whether the version or the environment is the problem, and
  the matching fix is one of the two bullets above.
- **Do not copy `.venv` to another computer.** It can be rebuilt;
  rebuilding it is uv's job. Share `pyproject.toml` and `uv.lock`
  instead.

## Windows

- Use **Windows Terminal with PowerShell** for the install step:
  `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`.
- If PowerShell refuses to run the script ("running scripts is
  disabled"), open PowerShell as your normal user (not administrator)
  and retry; if your workplace manages the machine, ask IT rather than
  changing execution policy on a managed laptop.
- Paths use backslashes (`C:\Users\you\dinner-table`). In VS Code's
  integrated terminal, `pwd` and `ls` still work in PowerShell.
- If `python` opens the Microsoft Store, that is the Windows app-alias
  stub, not your project Python. Use `uv run python ...` and the stub
  never gets a chance to interfere.

## macOS

- Install uv with `curl -LsSf https://astral.sh/uv/install.sh | sh`,
  then open a fresh Terminal window.
- macOS may ask to install "command line developer tools" the first
  time you use Git. Accepting is safe and normal.
- Apple Silicon vs Intel does not change any command in this book; uv
  fetches the right Python build either way.

## Linux

- Same install line as macOS. If `curl` is missing, install it with
  your distribution's package manager first (for example
  `sudo apt install curl` on Debian/Ubuntu).
- Do not use `sudo` with uv or pip for this book. Everything lives in
  your home folder and your project's `.venv`.

## VS Code

- Open the **folder** (`dinner-table`), not a single file, so the
  editor sees the whole project: File → Open Folder.
- If VS Code offers a Python extension, installing Microsoft's Python
  extension is fine; the book never depends on it.
- Save with Ctrl+S (Windows/Linux) or Cmd+S (macOS). An unsaved file is
  the quietest bug in programming: the terminal runs the old version
  while you stare at the new one.
