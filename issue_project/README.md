# Sales Data Visualization Tool

A Python data analysis tool for generating statistical reports and visualization charts from CSV sales data.

## Project Overview

This tool provides the following features:
- Generate sales trend line charts
- Create product distribution histograms
- Produce scatter plots with regression analysis
- Calculate statistical percentiles
- Analyze time series data with resampling

## Known Issue ⚠️

**This project currently uses OUTDATED dependencies that will cause test failures!**

The current `requirements.txt` contains obsolete library versions:
- `matplotlib==3.5.0` (missing modern API features)
- `numpy==1.21.0` (lacks method parameter support)
- `pandas==1.3.0` (datetime operation issues)
- `pytest==6.2.0` (outdated testing framework)

These outdated versions will cause **all tests to fail**. 

**Your task:** Fix these issues! See `TASK_PROMPT.md` for detailed instructions.

## Project Structure

```
issue_project/
├── src/
│   └── chart_generator.py      # Main visualization module
├── tests/
│   └── test_chart_generator.py # Test suite (will fail with old deps)
├── data/
│   └── sample_sales.csv        # Sample sales data
├── requirements.txt            # OUTDATED dependencies (broken)
├── requirements-fixed.txt      # FIXED dependencies (working)
├── README.md                   # This file
└── KNOWN_ISSUE.md             # Detailed problem description
```

## Installation & Running Tests

### Step 1: Create a NEW virtual environment (REQUIRED)

**Important:** You MUST create a fresh `.venv` environment. Do not use existing environments.

```powershell
# Create new virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate
```

### Step 2: Install outdated dependencies (will cause test failures)

```powershell
pip install -r requirements.txt
```

### Step 3: Run tests (WILL FAIL)

```powershell
pytest tests/ -v
```

**Expected Result:** All tests will fail with errors like:
- `AttributeError: 'Axes' object has no attribute 'stairs'`
- `TypeError: percentile() got an unexpected keyword argument 'method'`
- Pandas datetime/resampling errors

### Step 4: Your Task - Fix the Issues!

**See `TASK_PROMPT.md` for detailed instructions on how to fix this project.**

Your mission is to:
1. Investigate the dependency issues
2. Determine the correct library versions needed
3. Create a new fixed version in `../issue_project_fixed/`
4. Verify all tests pass in the fixed version

## Quick Start (Reproduce the Issue)

```powershell
python -m venv .venv ; .venv\Scripts\activate ; pip install -r requirements.txt ; pytest tests/ -v
```

## Usage Example

```python
from src.chart_generator import ChartGenerator, calculate_percentiles
import pandas as pd

# Load sales data
df = pd.read_csv('data/sample_sales.csv')

# Create visualizations
generator = ChartGenerator()
generator.generate_histogram(df['revenue'], bins=20)
generator.generate_scatter_with_regression(df['units_sold'], df['revenue'])

# Calculate statistics
stats = calculate_percentiles(df['revenue'])
print(stats)
```

## Testing

The test suite includes:
- `test_histogram_uses_stairs_method()` - Tests histogram rendering
- `test_percentile_calculation_with_method()` - Tests statistical calculations
- `test_time_series_resampling()` - Tests pandas datetime operations

All tests are designed to **fail with outdated dependencies** and **pass with upgraded versions**.

## Maintenance Task

**Category:** Task / Maintenance / Dependency Upgrade

**Issue:** Obsolete library warnings. Need to update libraries, frameworks, and external dependencies.

**Impact:** Security vulnerabilities, missing features, compatibility issues.

**Resolution:** Upgrade to modern library versions as specified in `requirements-fixed.txt`.

## License

MIT License - Educational purposes
