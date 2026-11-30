# Assessment guidance
1. Sets remove duplicates; lists preserve order; dictionaries associate keys with values. Normalize whitespace and case before deduplicating. Sorting makes reports deterministic.
2. Return sorted unique normalized hostnames, ignoring blank entries.
3. Trace hosts([' PC1 ','pc1','']) == ['pc1'] through reference.py.
4. Inspect hosts([]) == [] with a breakpoint.
5. Compare readability, dependencies and failure handling. Answers may vary.
