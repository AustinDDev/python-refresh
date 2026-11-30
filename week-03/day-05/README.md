# Week 3, Day 5: Reporting and aggregation

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain reporting and aggregation, implement a testable automation component, and diagnose failures without production access.

## Technical explanation
Aggregation converts operational records into decision-ready metrics. Counter is concise for categorical counts; explicit loops are useful for additional validation. Sort keys for stable output and distinguish zero records from missing data.

Enterprise context: an unattended script must communicate its inputs, outcomes and failures clearly. Count records by status and return a deterministic dictionary. Use synthetic inputs and separate business logic from external effects.

## Example contract
```python
from starter import summarize
assert summarize([{'status':'ok'},{'status':'failed'},{'status':'ok'}]) == {'failed':1,'ok':2}
```
Trace the input and expected result. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter signature and document inputs, outputs and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-03/day-05 -q`. Initial failure is expected.
3. Implement the contract: Count records by status and return a deterministic dictionary.
4. Inspect intermediate values with a breakpoint; rerun tests.
5. Remove debug prints and document any assumptions.

## Independent exercise
Add a negative test and an edge-case test. Compare your approach with an alternative standard-library design. Explain how the component behaves when run twice.

## Practical assignment
Integrate this component into the Automated IT Reporting Engine. Demonstrate a successful run and a failure using synthetic data. Document the expected exit behavior and verify no production systems are contacted.

## Common mistakes and debugging
Aggregation converts operational records into decision-ready metrics. Counter is concise for categorical counts; explicit loops are useful for additional validation. Sort keys for stable output and distinguish zero records from missing data. Reproduce failures with the smallest input. Inspect the traceback and avoid suppressing unexpected errors.

## Knowledge assessment
1. Why does reporting and aggregation matter for unattended IT automation?
2. Describe the component contract.
3. Explain the example result.
4. Describe one failure and a debugging technique.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Starter implemented independently.
- [ ] Supplied tests and new edge-case tests pass.
- [ ] Synthetic demonstration completed.
- [ ] All five questions answered before reading solutions.
