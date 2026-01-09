# Sales Data Visualization Tool (Fixed)

This is the fixed copy of the original `issue_project` with upgraded dependencies.

## What changed
- All source files and tests are identical to the original project
- `requirements.txt` updated with modern library versions so tests pass

## Quick verification
```powershell
cd issue_project_fixed
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest tests/ -v
```

See `SOLUTION.md` for details on why these versions were chosen. 