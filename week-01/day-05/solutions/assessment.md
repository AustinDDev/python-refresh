# Assessment guidance
1. Catch specific exceptions at the conversion boundary. Continue processing independent records while counting invalid values. Avoid broad exception handlers that hide programming defects.
2. Parse readings, returning valid floats and a count of rejected values.
3. Trace parse_readings(['10','bad',101]) == ([10.0],2) through reference.py.
4. Inspect parse_readings([]) == ([],0) with a breakpoint.
5. Compare readability, dependencies and failure handling. Answers may vary.
