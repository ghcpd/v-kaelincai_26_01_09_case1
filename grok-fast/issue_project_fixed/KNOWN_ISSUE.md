# Known Issue: Outdated Dependencies

## Issue Type
**Dependency Upgrade / Obsolete Library Warnings**

Category: Task / Maintenance / Dependency Upgrade

## Summary
The project uses outdated versions of critical Python libraries (matplotlib, numpy, pandas) that lack modern API features required by the codebase. This causes all tests to fail with various errors.

## Problem Points

### 1. Matplotlib Version Issue

**Problem:** `matplotlib==3.5.0` lacks the `stairs()` method

**Affected File:** `src/chart_generator.py`
- Function: `generate_histogram()`
- Line: ~35 (ax.stairs() call)

**Trigger Condition:**
When `generate_histogram()` is called, it attempts to use `ax.stairs()` method which doesn't exist in matplotlib 3.5.0.

**Expected Behavior:**
Create a stepped histogram visualization using modern stairs API.

**Actual Behavior:**
```
AttributeError: 'Axes' object has no attribute 'stairs'
```

**Fix Required:**
Upgrade to `matplotlib>=3.7.0` where the `stairs()` method was introduced.

---

### 2. NumPy Version Issue

**Problem:** `numpy==1.21.0` doesn't support the `method` parameter in `percentile()`

**Affected File:** `src/chart_generator.py`
- Function: `calculate_percentiles()`
- Lines: ~55-56 (percentile calls with method parameter)

**Trigger Condition:**
When `calculate_percentiles()` is called with the `method='linear'` parameter.

**Expected Behavior:**
Calculate percentiles using the linear interpolation method for more accurate results.

**Actual Behavior:**
```
TypeError: percentile() got an unexpected keyword argument 'method'
```

**Fix Required:**
Upgrade to `numpy>=1.24.0` which supports the `method` parameter for percentile calculations.

---

### 3. Pandas Version Issue

**Problem:** `pandas==1.3.0` has compatibility issues with modern datetime resampling

**Affected File:** `src/chart_generator.py`
- Function: `analyze_time_series()`
- Line: ~70 (resample operation)

**Trigger Condition:**
When performing time series resampling on datetime-indexed DataFrames.

**Expected Behavior:**
Properly resample time series data by daily intervals and calculate aggregations.

**Actual Behavior:**
Either raises errors or produces incorrect/incomplete results due to datetime handling bugs in pandas 1.3.0.

**Fix Required:**
Upgrade to `pandas>=1.5.0` which has improved datetime operations and resampling.

---

## Test Failures

### Test 1: `test_histogram_uses_stairs_method`
- **File:** `tests/test_chart_generator.py`
- **Fails on:** matplotlib 3.5.0
- **Error:** AttributeError when calling stairs()
- **Passes on:** matplotlib >= 3.7.0

### Test 2: `test_percentile_calculation_with_method`
- **File:** `tests/test_chart_generator.py`
- **Fails on:** numpy 1.21.0
- **Error:** TypeError for unexpected 'method' argument
- **Passes on:** numpy >= 1.24.0

### Test 3: `test_time_series_resampling`
- **File:** `tests/test_chart_generator.py`
- **Fails on:** pandas 1.3.0
- **Error:** Various datetime/resampling errors
- **Passes on:** pandas >= 1.5.0

## Reproduction Steps

1. Create fresh virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. Install outdated dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run tests to see failures:
   ```
   pytest tests/ -v
   ```

4. Observe failures for all three test cases listed above.

## Fix Strategy

### Your Task
Investigate the issues and determine the minimum required versions for each library that will make all tests pass.

**Requirements:**
1. Create a new fixed project in `../issue_project_fixed/`
2. Update `requirements.txt` with correct versions
3. Do NOT modify any source code files
4. Ensure all tests pass in the fixed version

**See `TASK_PROMPT.md` for complete instructions.**

---

## Root Cause Analysis

The code was written using modern API features from newer library versions, but the dependency file wasn't updated accordingly. This is a common maintenance issue where:

1. Developer uses newer local environment
2. Code works locally with newer libraries
3. requirements.txt not properly pinned/updated
4. Other environments with older libraries fail

## Prevention

1. **Pin dependencies properly** - Use specific version ranges
2. **Regular dependency audits** - Check for outdated packages monthly
3. **CI/CD testing** - Test with clean environments
4. **Dependency scanning tools** - Use tools like `pip-audit` or `safety`
5. **Documentation** - Keep CHANGELOG noting version requirements

## Security Implications

Using outdated libraries can expose the project to:
- Known security vulnerabilities (CVEs)
- Compatibility issues with other modern libraries
- Missing performance improvements
- Lack of bug fixes from newer versions

## References

- matplotlib 3.7.0 release notes: stairs() method introduction
- numpy 1.24.0 release notes: percentile method parameter
- pandas 1.5.0 release notes: datetime improvements
