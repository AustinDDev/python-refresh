# Week 4, Day 2: Pandas DataFrames

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand pandas dataframes, implement a reproducible analysis component and verify its behavior on synthetic ticket data.

## Explanation
A DataFrame is a labeled two-dimensional table. Series represent individual columns. Specify dtypes for identifiers to preserve leading zeros; inspect shape, dtypes and missing values before analysis.

Professional context: IT service desk reports should be reproducible and explain their assumptions. Read CSV text into a DataFrame with id, category and minutes columns. Never use real employee or customer records.

## Example contract
```python
import pandas as pd
from starter import load_tickets
assert load_tickets('id,category,minutes\n001,network,20\n').iloc[0]['id'] == '001'
```
The assertion describes the expected result without revealing implementation.

## Guided exercise
1. Select the academy virtual environment as your VS Code notebook kernel.
2. Open practice.ipynb and run its cells in order.
3. Implement starter.py: Read CSV text into a DataFrame with id, category and minutes columns.
4. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-04/day-02 -q`.
5. Inspect intermediate values, fix failures, restart the kernel and run all cells.

## Independent exercise
Create a new synthetic fixture with missing or unexpected values. Add a test and document the policy for handling them. Compare an explicit loop with a library operation where appropriate.

## Practical assignment
Integrate this capability into the IT Ticket Analytics Notebook. Include a Markdown explanation of inputs, assumptions, output and limitations.

## Common mistakes and debugging
A DataFrame is a labeled two-dimensional table. Series represent individual columns. Specify dtypes for identifiers to preserve leading zeros; inspect shape, dtypes and missing values before analysis. Inspect shape, dtypes and repr() as applicable. Reproduce errors in a fresh kernel before trusting the result.

## Knowledge assessment
1. Why is pandas dataframes useful for IT analytics?
2. Describe the input and output contract.
3. Explain the worked example.
4. Identify a failure case and a debugging method.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add an edge-case test.
- [ ] Restart kernel and run notebook successfully.
- [ ] Answer all five questions before opening solutions.
