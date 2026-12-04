# AI Usage Log

## Entry 1 - Week 1 Lab
- Tool: Antigravity (GitHub Copilot is also installed and signed in to my VS Code account)
- What I asked: Draft a Python function `average(grades)` that returns the average of a list of numbers, and assist with setting up the Week 1 repository workflow.
- What it gave me: An initial `average(grades)` implementation returning `sum(grades) / len(grades)`.
- What was wrong or missing: The initial function raised `ZeroDivisionError: division by zero` when given an empty list `[]` instead of returning `0` as required by the lab rules.
- How I checked it: I created `test_grades.py` with tests for a normal list, a single grade, an empty list, and a decimal average (`[80, 85]`), then ran `python -m pytest`. The empty list test failed on the first run, and all 4 tests passed after fixing the guard.
- What I changed: Added an `if not grades: return 0` check and docstring in `grades.py`, and added `test_decimal_average` to `test_grades.py`.
