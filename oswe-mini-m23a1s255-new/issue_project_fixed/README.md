# Sales Data Visualization Tool — fixed dependencies

This is a fixed copy of the original project with upgraded dependency pins so the
existing source code and tests run without modification.

## What I changed
- Upgraded `matplotlib`, `numpy`, and `pandas` to minimum versions that provide
  the APIs used by the code (see `requirements.txt`).
- Kept all `.py` source files identical to the original project.

## Quick instructions (Windows PowerShell)

1) Create and activate a fresh virtual environment (required):

```powershell
cd <path-to-this-folder>
python -m venv .venv
.\.venv\Scripts\Activate
```

2) Install the upgraded dependencies and run tests:

```powershell
.\.venv\Scripts\python.exe -m pip install -U pip setuptools
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

All tests should pass without any changes to the Python source files.

## Notes
- This directory is intentionally self-contained and safe to use in CI.
- See `SOLUTION.md` for the rationale and exact version choices.
