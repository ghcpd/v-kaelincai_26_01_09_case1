# Sales Data Visualization Tool (Fixed)

This is the fixed copy of the Sales Data Visualization Tool with upgraded dependencies so the test suite runs successfully.

Key fixes:
- Upgraded `matplotlib` to 3.7.2 (adds `stairs()`)
- Upgraded `numpy` to 1.24.4 (adds `method` parameter for `percentile()`)
- Upgraded `pandas` to 1.5.3 (improved datetime/resampling behavior)
- Upgraded `pytest` and `pytest-mock` for modern test tooling

Setup

1. Create a fresh virtual environment in this folder (required):

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install the upgraded dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the tests:

```powershell
pytest tests/ -v
```
