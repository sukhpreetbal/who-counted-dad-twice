# Chapter 3 — CLI cheat sheet

CLI means command line interface: typing commands in a terminal.
Looking a command up is normal professional practice. Keep this beside
you; nobody memorizes it all.

## Where am I, what's here

| Command | What it does |
|---|---|
| `pwd` | Print the folder you are standing in |
| `ls` | List files in the current folder (`dir` also works in PowerShell) |
| `ls -la` | List everything, including hidden files (macOS/Linux) |
| `cd dinner-table` | Step into a folder |
| `cd ..` | Step back out, one level up |
| `cd ~` | Go to your home folder |
| `mkdir data` | Make a new folder named `data` here |

## Files

| Command | What it does |
|---|---|
| `cat names.txt` | Print a file's contents (PowerShell: `Get-Content names.txt`) |
| `cp a.py b.py` | Copy a file (PowerShell: `Copy-Item`) |
| `mv old.py new.py` | Rename or move a file (PowerShell: `Move-Item`) |
| `rm scratch.txt` | Delete a file — no recycle bin, be sure first |

## Running this book's code

| Command | What it does |
|---|---|
| `uv run python guest_count.py` | Run a script in the project's environment |
| `uv run python --version` | Check the project's Python version |
| `uv add pandas` | Add a library to the project |
| `uv sync` | Rebuild `.venv` from `pyproject.toml` + `uv.lock` |

## Paths, in one breath

- Absolute path: the full address, works from anywhere
  (`/home/you/dinner-table/guest_count.py`,
  `C:\Users\you\dinner-table\guest_count.py`).
- Relative path: directions from where you stand (`data/names.txt`).
- `..` means the folder above. `.` means this folder.
- A `FileNotFoundError` usually means the file is fine and you are
  standing in the wrong folder. Run `pwd` and `ls` before changing code.

## Habits that save afternoons

- Name files lowercase with underscores or hyphens: `guest_count.py`.
  Spaces force quotes around paths forever.
- Press the up arrow to reuse your last command instead of retyping it.
- Tab completes file and folder names. If nothing completes, the name
  is probably wrong — that is information, use it.
- Ctrl+C stops a running command. It does not delete anything.
- Read tracebacks from the bottom up: last line first, then the line
  in your own file, then your assumptions at that line.
