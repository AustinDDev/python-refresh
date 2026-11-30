# Week 3, Day 4: Batch automation and error isolation

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain batch automation and error isolation, implement a testable automation component, and diagnose failures without production access.

## Technical explanation
Batch operations should isolate expected record-level errors. Do not catch every exception: programming defects should surface. Retain identifiers for retry and make side effects idempotent when possible.

Enterprise context: an unattended script must communicate its inputs, outcomes and failures clearly. Apply an injected operation to each asset and return successes and failures without stopping on ValueError. Use synthetic inputs and separate business logic from external effects.

## Example contract
```python
from starter import run_batch
assert run_batch(['1','bad','2'],int) == ([1,2],['bad'])
```
Trace the input and expected result. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter signature and document inputs, outputs and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-03/day-04 -q`. Initial failure is expected.
3. Implement the contract: Apply an injected operation to each asset and return successes and failures without stopping on ValueError.
4. Inspect intermediate values with a breakpoint; rerun tests.
5. Remove debug prints and document any assumptions.

## Independent exercise
Add a negative test and an edge-case test. Compare your approach with an alternative standard-library design. Explain how the component behaves when run twice.

## Practical assignment
Integrate this component into the Automated IT Reporting Engine. Demonstrate a successful run and a failure using synthetic data. Document the expected exit behavior and verify no production systems are contacted.

## Common mistakes and debugging
Batch operations should isolate expected record-level errors. Do not catch every exception: programming defects should surface. Retain identifiers for retry and make side effects idempotent when possible. Reproduce failures with the smallest input. Inspect the traceback and avoid suppressing unexpected errors.

## Knowledge assessment
1. Why does batch automation and error isolation matter for unattended IT automation?
2. Describe the component contract.
3. Explain the example result.
4. Describe one failure and a debugging technique.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Starter implemented independently.
- [ ] Supplied tests and new edge-case tests pass.
- [ ] Synthetic demonstration completed.
- [ ] All five questions answered before reading solutions.
