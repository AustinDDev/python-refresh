# Week 1, Day 2: Conditions and loops

**Time: 75 minutes** (15 reading, 15 demonstration, 20 guided practice, 15 independent work, 10 assessment).

## Objectives
- Explain conditions and loops and its professional tradeoffs.
- Implement `classify` with a predictable input/output contract.
- Diagnose a failing test and verify boundary behavior.

## Technical explanation
Use explicit thresholds and ordered branches: a critical reading must be checked before a warning. A loop can aggregate many readings without duplicating logic. Empty input needs an explicit policy.

In an enterprise IT workflow, this operation belongs at a clearly defined boundary. Classify readings as critical at 90, warning at 75, otherwise healthy. Keep the operation independent of production infrastructure: use literal fixtures, injected dependencies or local files. A caller should be able to distinguish a valid empty result from a failure. Document the contract before implementing it.

## Worked example
The following assertion is a specification, not the implementation.
```python
from starter import classify
assert classify([74,75,90]) == ['healthy','warning','critical']
```
Trace the arguments by hand and identify the expected return type.

## Guided exercise
1. Open starter.py and write down the input and output types.
2. Run `$env:ACADEMY_STUDENT='1'; python -m pytest week-01/day-02 -q` and observe the intentional failure.
3. Classify readings as critical at 90, warning at 75, otherwise healthy. Write pseudocode before implementing.
4. Run tests again. Inspect actual values and types using a VS Code breakpoint.
5. Remove temporary debug prints and rerun tests.

## Independent exercise
Add a third test for a different input, including a boundary or empty input where applicable. Compare an explicit implementation with a concise alternative and explain maintainability tradeoffs.

## Practical assignment
Integrate this operation into the System Health Checker. Create a synthetic demonstration script and document one failure scenario.

## Debugging and common mistakes
Use explicit thresholds and ordered branches: a critical reading must be checked before a warning. A loop can aggregate many readings without duplicating logic. Empty input needs an explicit policy. Inspect the smallest failing input with type() and repr(). Never change an expected result merely to make a test pass.

## Knowledge assessment
1. What problem does conditions and loops solve?
2. What is the input/output contract for classify?
3. Explain the worked example result.
4. What defect could occur and how would you detect it?
5. What alternative approach would you consider and why?

## Completion criteria
- [ ] Implement the starter independently.
- [ ] Pass student tests and add one test.
- [ ] Run the synthetic demonstration.
- [ ] Answer all five questions.

Reference answers are in solutions/.
