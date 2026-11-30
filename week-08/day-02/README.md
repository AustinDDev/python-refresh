# Week 8, Day 2: Integration and inventory reconciliation

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand integration and inventory reconciliation, integrate prior skills and produce verifiable capstone evidence.

## Technical explanation
Integration requires stable identifiers and explicit conflict policies. Set differences identify additions and removals without relying on record order. Duplicate identifiers should be validated upstream. Do not delete real assets automatically.

Enterprise context: a reliable automation platform combines domain logic, inventory adapters, analytics and controlled side effects. Return sorted asset IDs added, removed and shared between inventories. Use only synthetic data.

## Example contract
```python
from starter import reconcile
assert reconcile(['A1'],['A2']) == {'added':['A2'],'removed':['A1'],'shared':[]}
```
Trace the expected result before implementing the function.

## Guided exercise
1. Define inputs, outputs and acceptance criteria.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-08/day-02 -q`.
3. Implement the contract: Return sorted asset IDs added, removed and shared between inventories.
4. Add a negative or boundary test and inspect failures with a breakpoint.
5. Integrate into the capstone and record test evidence.

## Independent exercise
Design an integration scenario that combines at least two earlier weeks. Document expected behavior, failure handling and security assumptions. Compare an alternative design.

## Practical assignment
Apply this component to the Enterprise IT Automation Platform. Demonstrate a successful run and a controlled failure. Update the capstone README with evidence.

## Common mistakes and debugging
Integration requires stable identifiers and explicit conflict policies. Set differences identify additions and removals without relying on record order. Duplicate identifiers should be validated upstream. Do not delete real assets automatically. Reproduce failures with minimal fixtures before debugging the full workflow. Never conceal failing checks.

## Knowledge assessment
1. Why does integration and inventory reconciliation matter in an enterprise platform?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and a safe debugging method.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently.
- [ ] Pass tests and add a meaningful test.
- [ ] Integrate and document evidence.
- [ ] Answer all five questions before opening solutions.
