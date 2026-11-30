# Week 1, Day 1: Values and types

**Time: 75 minutes** (15 reading, 15 demonstration, 20 guided practice, 15 independent work, 10 assessment).

## Objectives
- Explain values and types and its professional tradeoffs.
- Implement `cpu_percent` with a predictable input/output contract.
- Diagnose a failing test and verify boundary behavior.

## Technical explanation
CPU utilization is a percentage, not a string. Convert at the input boundary; float accepts numeric strings but also NaN, so check finiteness before comparing. Booleans are integers in Python, which can surprise validation.

In an enterprise IT workflow, this operation belongs at a clearly defined boundary. Convert a CPU reading to a percentage and reject out-of-range values. Keep the operation independent of production infrastructure: use literal fixtures, injected dependencies or local files. A caller should be able to distinguish a valid empty result from a failure. Document the contract before implementing it.

## Worked example
The following small demonstration shows the contract as an executable assertion. It is a specification, not the implementation.
```python
from starter import cpu_percent
assert cpu_percent('42.5') == 42.5
```
Trace the arguments by hand, identify the expected return type, and explain why the result follows from the rule above. The initial failure is intentional.

## Guided exercise
1. Open `starter.py` and read the signature. Write down the input types and expected output.
2. Run `$env:ACADEMY_STUDENT='1'; python -m pytest week-01/day-01 -q` from the repository root. Observe the intentional failure.
3. Convert a CPU reading to a percentage and reject out-of-range values. Write pseudocode before coding; use the explanation above to select a data structure.
4. Run the tests again. If a test fails, inspect the actual value and type at the return statement using a VS Code breakpoint.
5. Remove temporary debug prints and rerun the tests.

## Independent exercise
Add a third test with a different input from the supplied examples. Try an empty input or a threshold boundary if applicable. Compare an alternative implementation (explicit loop versus comprehension, standard library versus dependency, or direct call versus injected dependency, as applicable). Explain which is easier to maintain.

## Practical assignment
Integrate this operation into the weekly project **System Health Checker**. Convert a CPU reading to a percentage and reject out-of-range values. Create a local demonstration script that invokes your function using synthetic input, prints the result, and documents one failure scenario. Do not copy reference code into the starter.

## Debugging and common mistakes
Booleans are integers in Python, which can surprise validation. Inspect the smallest failing input first; check types with `type()` and values with `repr()`. Avoid changing the expected result just to make a test pass. If external data is involved, inspect its shape before indexing it.

## Knowledge assessment
1. What problem does values and types solve in an IT application?
2. What is the input/output contract for `cpu_percent`?
3. Explain the expected result of the worked example.
4. What mistake described above could cause a defect, and how would you detect it?
5. What alternative approach would you consider, and what tradeoff would it introduce?

## Completion criteria
- [ ] Implement the starter without reading the reference.
- [ ] All supplied student tests pass and one new test is added.
- [ ] Demonstration script runs on synthetic data.
- [ ] Answer all five questions and explain one design tradeoff.

Reference implementation and assessment guidance are in `solutions/`; open only after attempting the work.
