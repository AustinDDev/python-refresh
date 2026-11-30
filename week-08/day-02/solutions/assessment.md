# Assessment guidance
1. Integration requires stable identifiers and explicit conflict policies. Set differences identify additions and removals without relying on record order. Duplicate identifiers should be validated upstream. Do not delete real assets automatically.
2. Return sorted asset IDs added, removed and shared between inventories.
3. Trace the example through reference.py.
4. Reproduce failure with a minimal synthetic fixture.
5. Compare maintainability, security and reliability.
