# Week 2, Day 5: REST APIs and mock transport

**75 minutes:** reading 15, example 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand rest apis and mock transport, implement a stable interface, and test realistic inventory inputs.

## Explanation
HTTP separates transport status from payload. A successful status does not guarantee a valid schema. Injecting a transport allows tests to simulate errors without credentials or network access. Real clients also need timeouts, covered in Week 6.

Professional context: asset inventory data may originate from multiple systems. Keep parsing separate from business rules and never assume external input is valid. Call an injected transport for /assets; return records on status 200 and raise on other statuses.

## Example contract
```python
from starter import fetch_assets
assert fetch_assets(lambda path: (200,[{'id':'A1'}])) == [{'id':'A1'}]
``
The assertion describes the expected behavior, not the implementation. Trace the input and output before writing code.

## Guided exercise
1. Read the starter and identify the input, output and failure conditions.
2. Set `$env:ACADEMY_STUDENT='1'` in PowerShell and run `python -m pytest week-02/day-05 -q`. Observe the intentional failure.
3. Implement the contract: Call an injected transport for /assets; return records on status 200 and raise on other statuses.
4. Use a breakpoint to inspect intermediate values; rerun tests.
5. Remove temporary debugging statements and document your interface.

## Independent exercise
Add a test for malformed input or an edge case not covered by the supplied tests. Decide whether to reject it or document a supported behavior. Compare your approach with an alternative and explain the tradeoff.

## Practical assignment
Integrate this capability into the IT Asset Inventory Manager. Use only synthetic assets. Demonstrate two valid records and one failure case.

## Common mistakes and debugging
HTTP separates transport status from payload. A successful status does not guarantee a valid schema. Injecting a transport allows tests to simulate errors without credentials or network access. Real clients also need timeouts, covered in Week 6. Inspect repr() and type() of the smallest failing input; check the traceback before adding exception handling. Do not silently discard unexpected errors.

## Knowledge assessment
1. Why is rest apis and mock transport useful in inventory software?
2. Describe the function or class contract.
3. Predict the worked example output and explain it.
4. Identify a failure case and how to reproduce it.
5. Describe an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add one edge-case test.
- [ ] Demonstrate the assignment with synthetic data.
- [ ] Answer all five questions before opening solutions.
