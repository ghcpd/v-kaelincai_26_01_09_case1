# Sales Data Visualization Tool (Fixed)

This is the fixed copy of the Sales Data Visualization Tool with updated dependencies so tests pass. The project files are identical to the original except for `requirements.txt` and `SOLUTION.md`.

## What changed
- Upgraded dependencies pinned in `requirements.txt` to versions that support used APIs.

## How to verify
1. Create a fresh virtual environment in this directory:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install the upgraded dependencies:

```powershell
pip install -r requirements.txt
```

3. Run tests:

```powershell
pytest tests/ -v
```

All tests should pass without modifying any source files.
