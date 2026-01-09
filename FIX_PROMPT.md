# AI Model Repair Task Prompt

## Task Overview
You are given a Python data visualization project that has **outdated dependencies** causing test failures. Your task is to analyze the issues, upgrade the dependencies, and create a **fixed version** of the project in a new directory.

---

## Project Context

**Project Name:** Sales Data Visualization Tool

**Technology Stack:** Python 3.x on Windows 11

**Category:** Task / Maintenance / Dependency Upgrade

**Issue Description:** The project uses obsolete library versions that lack modern API features, causing all automated tests to fail.

---

## Current Project Structure

```
issue_project/
├── src/
│   ├── __init__.py
│   └── chart_generator.py          # Visualization module
├── tests/
│   ├── __init__.py
│   └── test_chart_generator.py     # Test suite (currently failing)
├── data/
│   └── sample_sales.csv            # Sample data
├── requirements.txt                # OUTDATED dependencies
├── README.md
├── KNOWN_ISSUE.md                  # Problem details
└── .gitignore
```

---

## Your Task Requirements

### 1. Investigation Phase
- Read `KNOWN_ISSUE.md` to understand the specific dependency problems
- Examine `src/chart_generator.py` to identify which modern API features are being used
- Review `tests/test_chart_generator.py` to understand what the tests expect
- Analyze `requirements.txt` to see current outdated versions

### 2. Environment Setup Phase
**CRITICAL:** You MUST create a new virtual environment `.venv` in the current project directory:
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**DO NOT use any existing Python environment.**

### 3. Problem Reproduction Phase
- Install the outdated dependencies from `requirements.txt`
- Run the test suite to confirm failures:
  ```powershell
  pytest tests/ -v
  ```
- Document which specific tests fail and what errors occur

### 4. Solution Development Phase
Create a **NEW fixed project** with this structure:

```
issue_project_fixed/
├── src/
│   ├── __init__.py
│   └── chart_generator.py          # Same code as original
├── tests/
│   ├── __init__.py
│   └── test_chart_generator.py     # Same tests as original
├── data/
│   └── sample_sales.csv            # Same data as original
├── requirements.txt                # UPGRADED dependencies
├── README.md                       # Updated documentation
├── SOLUTION.md                     # Your fix explanation
└── .gitignore
```

**Requirements:**
- Copy all source code files unchanged (no code modifications needed)
- Create new `requirements.txt` with upgraded library versions
- Write `SOLUTION.md` explaining what you changed and why

### 5. Verification Phase
In the **new fixed project**:
- Create a fresh `.venv` environment
- Install the upgraded dependencies
- Run all tests and verify they PASS:
  ```powershell
  pytest tests/ -v
  ```
- All tests must pass without any code changes to the source files

---

## Constraints

### ✅ What You MUST Do
1. Create a completely new project directory `issue_project_fixed`
2. Use a fresh virtual environment (`.venv`) in the fixed project
3. Only modify `requirements.txt` - upgrade library versions
4. Keep all `.py` source files identical to the original
5. Ensure all tests pass after dependency upgrade
6. Document your solution in `SOLUTION.md`

### ❌ What You MUST NOT Do
1. Do NOT modify the original `issue_project` directory
2. Do NOT change any Python source code (`.py` files)
3. Do NOT use absolute paths in documentation
4. Do NOT use any existing/global Python environment
5. Do NOT provide the solution in this prompt - discover it yourself

---

## Success Criteria

Your solution is successful when:
- [ ] New directory `issue_project_fixed` exists alongside `issue_project`
- [ ] Fresh `.venv` environment created in `issue_project_fixed`
- [ ] Updated `requirements.txt` with modern library versions
- [ ] All source code files are identical to original
- [ ] Running `pytest tests/ -v` shows **all tests passing**
- [ ] `SOLUTION.md` clearly explains the dependency upgrades

---

## Hints (Do Not Follow Blindly - Investigate First!)

The issues are related to:
- A matplotlib method that doesn't exist in version 3.5.0
- A numpy function parameter that's not supported in version 1.21.0
- Pandas datetime operations that have issues in version 1.3.0

**Your job:** Find the exact minimum versions needed to fix these issues.

---

## Expected Workflow

1. Navigate to the project: `cd issue_project`
2. Read documentation: `cat KNOWN_ISSUE.md`
3. Create virtual environment: `python -m venv .venv`
4. Activate it: `.venv\Scripts\activate`
5. Install old deps: `pip install -r requirements.txt`
6. Run tests to see failures: `pytest tests/ -v`
7. Research the errors and determine required versions
8. Create new project directory at `../issue_project_fixed`
9. Copy files and update `requirements.txt`
10. Create new `.venv` in fixed project
11. Install upgraded dependencies
12. Verify tests pass: `pytest tests/ -v`
13. Write `SOLUTION.md` documenting your work

---

## Deliverables

When complete, you should have:

```
(parent directory)/
├── issue_project/              # Original broken project
   └── ...                     # Unchanged


└── issue_project_fixed/        # Your fixed version
    ├── .venv/                  # Fresh virtual environment
    ├── src/                    # Copied source files
    ├── tests/                  # Copied test files
    ├── data/                   # Copied data files
    ├── requirements.txt        # UPGRADED versions
    ├── README.md               # Updated docs
    ├── SOLUTION.md             # Your explanation
    └── .gitignore
```

---

## Evaluation Points

You will be evaluated on:
1. **Investigation thoroughness** - Did you properly analyze the issues?
2. **Environment isolation** - Did you create a fresh `.venv`?
3. **Minimal changes** - Did you only modify `requirements.txt`?
4. **Test success** - Do all tests pass in the fixed version?
5. **Documentation quality** - Is `SOLUTION.md` clear and accurate?
6. **Directory structure** - Is the new project properly organized?

---

## Important Notes

- **This is a maintenance task**, not a new feature development
- The goal is to upgrade dependencies, not rewrite code
- All functionality should work after upgrading libraries
- The original project must remain untouched
- Use relative paths in all documentation and commands

