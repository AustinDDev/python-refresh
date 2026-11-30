# Week 6, Day 3: Pagination

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand pagination, implement a testable SDK component and handle external failures predictably.

## Technical explanation
Pagination limits response size. A cursor is opaque; do not construct it yourself. Detect repeated cursors and cap requests to prevent infinite loops. A missing next cursor marks completion under this contract.

Enterprise context: SDKs hide transport details while preserving a clear contract for application developers. Collect items from cursor-based pages, stop at None, reject repeated cursors and enforce a page limit. Use injected mock transports and synthetic data only.

## Example contract
```python
from starter import collect_pages
assert collect_pages(lambda c: {'items':[1],'next':None}) == [1]
``
Trace the input and expected output. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter and document inputs, outputs and failure conditions.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-06/day-03 -q`.
3. Implement the contract: Collect items from cursor-based pages, stop at None, reject repeated cursors and enforce a page limit.
4. Simulate an error using a local fixture or mock. Inspect the traceback and rerun tests.
5. Document assumptions and confirm no live service was contacted.

## Independent exercise
Add a negative test and an edge-case test. Compare an alternative interface and explain its impact on callers, security and reliability.

## Practical assignment
Integrate this capability into the Enterprise Asset Management SDK. Demonstrate success and failure using synthetic data and a mock transport.

## Common mistakes and debugging
Pagination limits response size. A cursor is opaque; do not construct it yourself. Detect repeated cursors and cap requests to prevent infinite loops. A missing next cursor marks completion under this contract. Inspect the smallest failing fixture. Never include real secrets in test data or logs.

## Knowledge assessment
1. Why is pagination important in SDK development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it safely.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add edge-case tests.
- [ ] Demonstrate mock success and failure.
- [ ] Answer all five questions before opening solutions.
