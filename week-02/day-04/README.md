# Week 2, Day 4: File handling

**75 minutes:** reading 15, example 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand file handling, implement a stable interface, and test realistic inventory inputs.

## Explanation
Path objects avoid platform-specific separator assumptions. Specify UTF-8 explicitly and use context managers or Path.write_text to close handles. Writing directly can leave a partial file on failure; production systems often write a temporary file then replace the target.

Professional context: asset inventory data may originate from multiple systems. Keep parsing separate from business rules and never assume external input is valid. Write an inventory as UTF-8 JSON using pathlib.

## Example contract
```python
from pathlib import Path
from starter import save_inventory
p = Path('demo.json')
assert save_inventory(p, [{'id':'A1'}]) is None
``
The assertion describes the expected behavior, not the implementation. Trace the input and output before writing code.

## Guided exercise
1. Read the starter and identify the input, output and failure conditions.
2. Set `$env:ACADEMY_STUDENT='1'` in PowerShell and run `python -m pytest week-02/day-04 -q`. Observe the intentional failure.
3. Implement the contract: Write an inventory as UTF-8 JSON using pathlib.
4. Use a breakpoint to inspect intermediate values; rerun tests.
5. Remove temporary debugging statements and document your interface.

## Independent exercise
Add a test for malformed input or an edge case not covered by the supplied tests. Decide whether to reject it or document a supported behavior. Compare your approach with an alternative and explain the tradeoff.

## Practical assignment
Integrate this capability into the IT Asset Inventory Manager. Use only synthetic assets. Demonstrate two valid records and one failure case.

## Common mistakes and debugging
Path objects avoid platform-specific separator assumptions. Specify UTF-8 explicitly and use context managers or Path.write_text to close handles. Writing directly can leave a partial file on failure; production systems often write a temporary file then replace the target. Inspect repr() and type() of the smallest failing input; check the traceback before adding exception handling. Do not silently discard unexpected errors.

## Knowledge assessment
1. Why is file handling useful in inventory software?
2. Describe the function or class contract.
3. Predict the worked example output and explain it.
4. Identify a failure case and how to reproduce it.
5. Describe an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add one edge-case test.
- [ ] Demonstrate the assignment with synthetic data.
- [ ] Answer all five questions before opening solutions.
