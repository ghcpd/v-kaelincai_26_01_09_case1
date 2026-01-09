# Sales Data Visualization Tool

A Python data analysis tool for generating statistical reports and visualization charts from CSV sales data.

## Project Overview

This tool provides the following features:
- Generate sales trend line charts
- Create product distribution histograms
- Produce scatter plots with regression analysis
- Calculate statistical percentiles
- Analyze time series data with resampling

## Project Status ✅

**This is the FIXED version with upgraded dependencies!**

All issues have been resolved by upgrading library versions:
- `matplotlib>=3.7.0` (includes stairs() method)
- `numpy>=1.24.0` (includes method parameter support)
- `pandas>=1.5.0` (improved datetime operations)
- `pytest>=7.4.0` (modern testing framework)

All tests now **PASS** with these upgraded versions.

## Project Structure

```
issue_project_fixed/
├── src/
│   └── chart_generator.py      # Main visualization module
├── tests/
│   └── test_chart_generator.py # Test suite (all passing)
├── data/
│   └── sample_sales.csv        # Sample sales data
├── requirements.txt            # UPGRADED dependencies (fixed)
├── README.md                   # This file
├── SOLUTION.md                 # Explanation of fixes
└── .gitignore
```

## Installation & Running Tests

### Step 1: Create a NEW virtual environment (REQUIRED)

```powershell
# Create new virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate
```

### Step 2: Install upgraded dependencies

```powershell
pip install -r requirements.txt
```

### Step 3: Run tests (WILL PASS)

```powershell
pytest tests/ -v
```

**Expected Result:** All tests will pass successfully!

## Quick Start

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
- `test_histogram_uses_stairs_method()` - Tests histogram rendering with modern matplotlib
- `test_percentile_calculation_with_method()` - Tests statistical calculations with numpy
- `test_time_series_resampling()` - Tests pandas datetime operations

All tests are now **passing** with the upgraded dependencies!

## What Was Fixed

See [SOLUTION.md](SOLUTION.md) for a detailed explanation of all the dependency upgrades and why they were necessary.

## License

MIT License - Educational purposes
