# Week 4, Day 5: Visualization and analysis

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand visualization and analysis, implement a reproducible analysis component and verify its behavior on synthetic ticket data.

## Explanation
Choose a bar chart for categorical counts. Label axes and distinguish counts from rates. Return the Axes instead of calling show inside reusable functions; this allows notebook display, saving and testing. A chart describes patterns but does not establish causation.

Professional context: IT service desk reports should be reproducible and explain their assumptions. Return a Matplotlib Axes showing ticket counts by category. Never use real employee or customer records.

## Example contract
```python
import pandas as pd
from starter import plot_categories
assert plot_categories(pd.DataFrame({'category':['network','network','hardware']})).get_ylabel() == 'Ticket count'
```
The assertion describes the expected result without revealing implementation.

## Guided exercise
1. Select the academy virtual environment as your VS Code notebook kernel.
2. Open practice.ipynb and run its cells in order.
3. Implement starter.py: Return a Matplotlib Axes showing ticket counts by category.
4. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-04/day-05 -q`.
5. Inspect intermediate values, fix failures, restart the kernel and run all cells.

## Independent exercise
Create a new synthetic fixture with missing or unexpected values. Add a test and document the policy for handling them. Compare an explicit loop with a library operation where appropriate.

## Practical assignment
Integrate this capability into the IT Ticket Analytics Notebook. Include a Markdown explanation of inputs, assumptions, output and limitations.

## Common mistakes and debugging
Choose a bar chart for categorical counts. Label axes and distinguish counts from rates. Return the Axes instead of calling show inside reusable functions; this allows notebook display, saving and testing. A chart describes patterns but does not establish causation. Inspect shape, dtypes and repr() as applicable. Reproduce errors in a fresh kernel before trusting the result.

## Knowledge assessment
1. Why is visualization and analysis useful for IT analytics?
2. Describe the input and output contract.
3. Explain the worked example.
4. Identify a failure case and a debugging method.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add an edge-case test.
- [ ] Restart kernel and run notebook successfully.
- [ ] Answer all five questions before opening solutions.
