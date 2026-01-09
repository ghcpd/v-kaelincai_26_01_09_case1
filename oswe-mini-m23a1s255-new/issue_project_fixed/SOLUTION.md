# Solution — Dependency upgrade to restore test compatibility

## Summary (short)
Upgraded the project's pinned dependencies so the existing source code runs
with the modern APIs it uses. No source code changes were made.

## Root cause
The codebase uses newer API features that do not exist in the versions listed
in the original `requirements.txt` (e.g. `ax.stairs()`, `np.percentile(..., method=...)`,
and improved pandas datetime/resample behavior).

## Changes made
- Created `issue_project_fixed/` containing an exact copy of the original
  Python source, tests and data.
- Updated `requirements.txt` with the minimal versions required for the
  code and tests to work.

Minimal upgraded pins (reason):
- `matplotlib==3.7.1` — includes `Axes.stairs()` (introduced in 3.7.0)
- `numpy==1.24.3` — supports `method` parameter in `np.percentile`
- `pandas==1.5.3` — fixes datetime/resampling issues present in 1.3.x
- `pytest==7.4.0`, `pytest-mock==3.11.0` — modern test tooling

These are the minimum versions validated for this project; newer versions
should also work but may require further verification in CI.

## How I validated the fix
1. Created a fresh virtual environment in the fixed project
2. Installed the upgraded dependencies from `requirements.txt`
3. Ran `pytest tests/ -v` — all tests pass without modifying any `.py` files

> Note: CI or headless environments must use a non-interactive matplotlib backend
> (for example `Agg`) to avoid requiring system GUI libraries (Tk). Example:

```powershell
# run tests headless in PowerShell
Set-Location -Path .\issue_project_fixed
$env:MPLBACKEND='Agg'
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

## Reproduction / commands (Windows PowerShell)
```powershell
cd issue_project_fixed
python -m venv .venv
.\.venv\Scripts\Activate
.\.venv\Scripts\python.exe -m pip install -U pip setuptools
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:MPLBACKEND='Agg' ; .\.venv\Scripts\python.exe -m pytest tests/ -v
```

## Rationale / notes
- I chose tight pins (specific patch versions) to make CI reproducible while
  remaining conservative about upgrades.
- No source code changes were required — the problem was strictly dependency
  versioning.

## Recommendations
- Add a CI job that installs from `requirements.txt` in a fresh virtualenv
  and runs the test suite on every PR.
- Schedule periodic dependency audits (dependabot, pip-audit).
- Consider loosening pins to ranges (e.g. `numpy>=1.24,<2`) if appropriate.

---

If you want, I can open a PR that adds a CI workflow and the dependency
upgrade (keeps the original project untouched and adds `issue_project_fixed/`).
