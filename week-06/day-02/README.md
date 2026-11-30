# Week 6, Day 2: Authentication and secrets

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand authentication and secrets, implement a testable SDK component and handle external failures predictably.

## Technical explanation
Bearer tokens grant access to whoever possesses them. Read secrets from environment variables or a secret manager in real applications; never log or commit them. Use only synthetic tokens in tests. HTTPS is essential for real transport.

Enterprise context: SDKs hide transport details while preserving a clear contract for application developers. Return bearer authorization headers; reject blank tokens. Use injected mock transports and synthetic data only.

## Example contract
```python
from starter import auth_headers
assert auth_headers('synthetic-token') == {'Authorization':'Bearer synthetic-token'}
``
Trace the input and expected output. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter and document inputs, outputs and failure conditions.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-06/day-02 -q`.
3. Implement the contract: Return bearer authorization headers; reject blank tokens.
4. Simulate an error using a local fixture or mock. Inspect the traceback and rerun tests.
5. Document assumptions and confirm no live service was contacted.

## Independent exercise
Add a negative test and an edge-case test. Compare an alternative interface and explain its impact on callers, security and reliability.

## Practical assignment
Integrate this capability into the Enterprise Asset Management SDK. Demonstrate success and failure using synthetic data and a mock transport.

## Common mistakes and debugging
Bearer tokens grant access to whoever possesses them. Read secrets from environment variables or a secret manager in real applications; never log or commit them. Use only synthetic tokens in tests. HTTPS is essential for real transport. Inspect the smallest failing fixture. Never include real secrets in test data or logs.

## Knowledge assessment
1. Why is authentication and secrets important in SDK development?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and how to reproduce it safely.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Implement starter independently.
- [ ] Pass supplied tests and add edge-case tests.
- [ ] Demonstrate mock success and failure.
- [ ] Answer all five questions before opening solutions.
