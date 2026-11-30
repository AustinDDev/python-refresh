# Week 8, Day 3: Operational analytics and reporting

**75 minutes:** reading 15, demonstration 10, guided practice 20, independent work 20, assessment 10.

## Objectives
Understand operational analytics and reporting, integrate prior skills and produce verifiable capstone evidence.

## Technical explanation
Define metrics and denominators before calculating them. An inclusive threshold counts equality as meeting the SLA. Empty datasets require explicit handling. Report limitations and avoid attributing causation to descriptive metrics.

Enterprise context: a reliable automation platform combines domain logic, inventory adapters, analytics and controlled side effects. Return total tickets and number within an inclusive SLA target. Use only synthetic data.

## Example contract
```python
from starter import sla_summary
assert sla_summary([10,30,31],30) == {'total':3,'within':2}
```
Trace the expected result before implementing the function.

## Guided exercise
1. Define inputs, outputs and acceptance criteria.
2. Set `$env:ACADEMY_STUDENT='1'` and run `python -m pytest week-08/day-03 -q`.
3. Implement the contract: Return total tickets and number within an inclusive SLA target.
4. Add a negative or boundary test and inspect failures with a breakpoint.
5. Integrate into the capstone and record test evidence.

## Independent exercise
Design an integration scenario that combines at least two earlier weeks. Document expected behavior, failure handling and security assumptions. Compare an alternative design.

## Practical assignment
Apply this component to the Enterprise IT Automation Platform. Demonstrate a successful run and a controlled failure. Update the capstone README with evidence.

## Common mistakes and debugging
Define metrics and denominators before calculating them. An inclusive threshold counts equality as meeting the SLA. Empty datasets require explicit handling. Report limitations and avoid attributing causation to descriptive metrics. Reproduce failures with minimal fixtures before debugging the full workflow. Never conceal failing checks.

## Knowledge assessment
1. Why does operational analytics and reporting matter in an enterprise platform?
2. Describe the public contract.
3. Explain the example result.
4. Identify a failure and a safe debugging method.
5. Compare an alternative design and its tradeoffs.

## Completion criteria
- [ ] Implement independently.
- [ ] Pass tests and add a meaningful test.
- [ ] Integrate and document evidence.
- [ ] Answer all five questions before opening solutions.
