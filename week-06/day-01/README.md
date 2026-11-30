# Week 6, Day 1: HTTP client interfaces

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand http client interfaces, implement a testable SDK component and handle external failures predictably.

## Technical explanation
An SDK wraps transport details behind a stable interface. Explicit timeouts prevent indefinite waits. Inject a transport so tests need no network. Treat status and payload validation separately.

Enterprise context: SDKs hide transport details while preserving a clear contract for application developers. Call an injected HTTP transport with a five-second timeout and return a successful payload. Use injected mock transports and synthetic data only.

## Example contract
```python
from starter import get_json
assert get_json(lambda path,timeout:(200,{'id':1}),'/assets') == {'id':1}
``
Trace the input and expected output. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter and document inputs, outputs and failure conditions.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-06/day-01 -q`.
3. Implement the contract: Call an injected HTTP transport with a five-second timeout and return a successful payload.
4. Simulate an error using a local fixture or mock. Inspect the traceback and rerun tests.
5. Document assumptions and confirm no live service was contacted.

## Independent exercise
Add a negative test and an edge-case test. Compare an alternative interface and explain its impact on callers, security and reliability.

## Practical assignment
Integrate this capability into the Enterprise Asset Management SDK. Demonstrate success and failure using synthetic data and a mock transport.

## Common mistakes and debugging
An SDK wraps transport details behind a stable interface. Explicit timeouts prevent indefinite waits. Inject a transport so tests need no network. Treat status and payload validation separately. Inspect the smallest failing fixture. Never include real secrets in test data or logs.

## Knowledge assessment
1. Why is http client interfaces important in SDK development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it safely.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add edge-case tests.
- [ ] Demonstrate mock success and failure.
- [ ] Answer all five questions before opening solutions.
