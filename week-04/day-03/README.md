# Week 4, Day 3: NumPy and descriptive statistics

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand numpy and descriptive statistics, implement a reproducible analysis component and verify its behavior on synthetic ticket data.

## Explanation
NumPy arrays support vectorized operations with consistent dtypes. NaN and infinity are distinct from zero. Filter nonfinite values explicitly and avoid interpreting an empty sample as zero.

Professional context: IT service desk reports should be reproducible and explain their assumptions. Return the mean of finite numeric durations, or None when none exist. Never use real employee or customer records.

## Example contract
```python
import pandas as pd
from starter import mean_minutes
assert mean_minutes([10,20,float('nan')]) == 15
```
The assertion describes the expected result without revealing implementation.

## Guided exercise
1. Select the academy virtual environment as your VS Code notebook kernel.
2. Open practice.ipynb and run its cells in order.
3. Implement starter.py: Return the mean of finite numeric durations, or None when none exist.
4. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-04/day-03 -q`.
5. Inspect intermediate values, fix failures, restart the kernel and run all cells.

## Independent exercise
Create a new synthetic fixture with missing or unexpected values. Add a test and document the policy for handling them. Compare an explicit loop with a library operation where appropriate.

## Practical assignment
Integrate this capability into the IT Ticket Analytics Notebook. Include a Markdown explanation of inputs, assumptions, output and limitations.

## Common mistakes and debugging
NumPy arrays support vectorized operations with consistent dtypes. NaN and infinity are distinct from zero. Filter nonfinite values explicitly and avoid interpreting an empty sample as zero. Inspect shape, dtypes and repr() as applicable. Reproduce errors in a fresh kernel before trusting the result.

## Knowledge assessment
1. Why is numpy and descriptive statistics useful for IT analytics?
2. Describe the input and output contract.
3. Explain the worked example.
4. Identify a failure case and a debugging method.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add an edge-case test.
- [ ] Restart kernel and run notebook successfully.
- [ ] Answer all five questions before opening solutions.
