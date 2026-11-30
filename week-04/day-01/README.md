# Week 4, Day 1: Jupyter and reproducibility

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand jupyter and reproducibility, implement a reproducible analysis component and verify its behavior on synthetic ticket data.

## Explanation
Notebooks combine narrative, code and output. The kernel retains state, so cells executed out of order may hide missing dependencies. Restart and run all before sharing. Keep reusable logic in modules and notebooks focused on exploration.

Professional context: IT service desk reports should be reproducible and explain their assumptions. Count synthetic ticket records. Never use real employee or customer records.

## Example contract
```python
import pandas as pd
from starter import ticket_count
assert ticket_count([{'id':1},{'id':2}]) == 2
```
The assertion describes the expected result without revealing implementation.

## Guided exercise
1. Select the academy virtual environment as your VS Code notebook kernel.
2. Open practice.ipynb and run its cells in order.
3. Implement starter.py: Count synthetic ticket records.
4. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-04/day-01 -q`.
5. Inspect intermediate values, fix failures, restart the kernel and run all cells.

## Independent exercise
Create a new synthetic fixture with missing or unexpected values. Add a test and document the policy for handling them. Compare an explicit loop with a library operation where appropriate.

## Practical assignment
Integrate this capability into the IT Ticket Analytics Notebook. Include a Markdown explanation of inputs, assumptions, output and limitations.

## Common mistakes and debugging
Notebooks combine narrative, code and output. The kernel retains state, so cells executed out of order may hide missing dependencies. Restart and run all before sharing. Keep reusable logic in modules and notebooks focused on exploration. Inspect shape, dtypes and repr() as applicable. Reproduce errors in a fresh kernel before trusting the result.

## Knowledge assessment
1. Why is jupyter and reproducibility useful for IT analytics?
2. Describe the input and output contract.
3. Explain the worked example.
4. Identify a failure case and a debugging method.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add an edge-case test.
- [ ] Restart kernel and run notebook successfully.
- [ ] Answer all five questions before opening solutions.
