# Assessment guidance
1. Functions isolate reusable calculations. Type hints communicate contracts but do not enforce them at runtime. Validate capacity before division; reject usage outside the physical range.
2. Calculate used disk percentage; reject nonpositive capacity and invalid usage.
3. Trace disk_percent(25,100) == 25 through reference.py.
4. Inspect disk_percent(0,1) == 0 with a breakpoint.
5. Compare readability, dependencies and failure handling. Answers may vary.
