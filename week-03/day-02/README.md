# Week 3, Day 2: Configuration management

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Explain configuration management, implement a testable automation component, and diagnose failures without production access.

## Technical explanation
Separate configuration from code. Define precedence explicitly: defaults, file, then overrides. Reject unknown or invalid settings rather than silently accepting typos. Never commit real credentials.

Enterprise context: an unattended script must communicate its inputs, outcomes and failures clearly. Load JSON settings, apply explicit overrides, validate positive integer timeout. Use synthetic inputs and separate business logic from external effects.

## Example contract
```python
from starter import load_config
assert load_config('{}',{})['timeout'] == 10
```
Trace the input and expected result. This assertion specifies behavior without revealing implementation.

## Guided exercise
1. Read the starter signature and document inputs, outputs and failure behavior.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-03/day-02 -q`. Initial failure is expected.
3. Implement the contract: Load JSON settings, apply explicit overrides, validate positive integer timeout.
4. Inspect intermediate values with a breakpoint; rerun tests.
5. Remove debug prints and document any assumptions.

## Independent exercise
Add a negative test and an edge-case test. Compare your approach with an alternative standard-library design. Explain how the component behaves when run twice.

## Practical assignment
Integrate this component into the Automated IT Reporting Engine. Demonstrate a successful run and a failure using synthetic data. Document the expected exit behavior and verify no production systems are contacted.

## Common mistakes and debugging
Separate configuration from code. Define precedence explicitly: defaults, file, then overrides. Reject unknown or invalid settings rather than silently accepting typos. Never commit real credentials. Reproduce failures with the smallest input. Inspect the traceback and avoid suppressing unexpected errors.

## Knowledge assessment
1. Why does configuration management matter for unattended IT automation?
2. Describe the component contract.
3. Explain the example result.
4. Describe one failure and a debugging technique.
5. Compare an alternative approach and its tradeoffs.

## Completion criteria
- [ ] Starter implemented independently.
- [ ] Supplied tests and new edge-case tests pass.
- [ ] Synthetic demonstration completed.
- [ ] All five questions answered before reading solutions.
