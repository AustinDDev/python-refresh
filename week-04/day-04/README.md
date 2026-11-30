# Week 4, Day 4: Cleaning and grouping

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand cleaning and grouping, implement a reproducible analysis component and verify its behavior on synthetic ticket data.

## Explanation
Data cleaning is a documented transformation, not an opportunity to hide inconvenient records. Copy the input to avoid mutation. Coerce invalid numbers to missing values, record exclusions and normalize categories before grouping.

Professional context: IT service desk reports should be reproducible and explain their assumptions. Normalize category labels, coerce minutes to numeric and remove missing or negative durations. Never use real employee or customer records.

## Example contract
```python
import pandas as pd
from starter import clean_tickets
assert len(clean_tickets(pd.DataFrame({'category':[' Network ','other'],'minutes':['20','bad']}))) == 1
```
The assertion describes the expected result without revealing implementation.

## Guided exercise
1. Select the academy virtual environment as your VS Code notebook kernel.
2. Open practice.ipynb and run its cells in order.
3. Implement starter.py: Normalize category labels, coerce minutes to numeric and remove missing or negative durations.
4. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-04/day-04 -q`.
5. Inspect intermediate values, fix failures, restart the kernel and run all cells.

## Independent exercise
Create a new synthetic fixture with missing or unexpected values. Add a test and document the policy for handling them. Compare an explicit loop with a library operation where appropriate.

## Practical assignment
Integrate this capability into the IT Ticket Analytics Notebook. Include a Markdown explanation of inputs, assumptions, output and limitations.

## Common mistakes and debugging
Data cleaning is a documented transformation, not an opportunity to hide inconvenient records. Copy the input to avoid mutation. Coerce invalid numbers to missing values, record exclusions and normalize categories before grouping. Inspect shape, dtypes and repr() as applicable. Reproduce errors in a fresh kernel before trusting the result.

## Knowledge assessment
1. Why is cleaning and grouping useful for IT analytics?
2. Describe the input and output contract.
3. Explain the worked example.
4. Identify a failure case and a debugging method.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add an edge-case test.
- [ ] Restart kernel and run notebook successfully.
- [ ] Answer all five questions before opening solutions.
