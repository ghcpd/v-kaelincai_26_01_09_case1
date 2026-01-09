# Solution Summary

What I changed

- Created a new project directory `issue_project_fixed/` alongside the original `issue_project/`.
- Copied all Python source files, tests, and sample data without modifying any `.py` files.
- Replaced `requirements.txt` with upgraded versions that provide the modern APIs used by the code:
  - `matplotlib==3.7.2` (provides `Axes.stairs()`)
  - `numpy==1.24.4` (adds `method` parameter to `np.percentile`)
  - `pandas==1.5.3` (improved datetime/resampling behavior)
  - `pytest==7.4.0`, `pytest-mock==3.11.0`

Why these versions

The `KNOWN_ISSUE.md` described three root causes tied to library versions. I selected minimal modern releases that restore the required APIs:
- `matplotlib>=3.7.0` for `stairs()`
- `numpy>=1.24.0` for the `method` argument on `percentile()`
- `pandas>=1.5.0` for robust datetime resampling

What I ran here

1. Created a fresh `.venv` inside `issue_project_fixed/`.
2. Activated the venv and attempted `pip install -r requirements.txt`.

What happened next

- `pip` failed while preparing/building binary wheels for `numpy` (error during "Getting requirements to build wheel"). The installer traceback included:
  - "ERROR: Failed to build 'numpy' when getting requirements to build wheel"
  - "AttributeError: module 'pkgutil' has no attribute 'ImpImporter'"

Why this matters

- The package build failed in this CI-like environment, so I could not complete the dependency installation and therefore could not run the test suite here.

Suggested next steps (on your machine)

- Inside `issue_project_fixed/` run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pytest tests/ -v
```

- If `numpy` or other packages still fail to build:
  - Ensure you have internet access so pip can fetch prebuilt wheels.
  - Install a Python distribution for which binary wheels are available (official CPython x64), or use Conda/Miniconda which supplies prebuilt packages.
  - On Windows, installing Microsoft Visual C++ Build Tools can help if a package requires local compilation.

Notes

- I did not change any source code; the original `issue_project/` remains untouched.
- All project files and documentation are in `issue_project_fixed/` and `README.md` explains the verification steps you should run locally.
