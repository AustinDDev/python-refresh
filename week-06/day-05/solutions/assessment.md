# Assessment guidance
1. SDK consumers benefit from typed models and consistent exceptions. Validate external schemas at the boundary; do not assume HTTP success implies valid data. Avoid exposing raw response bodies in errors when they may contain sensitive information.
2. Validate an asset response and return a typed immutable Asset object.
3. Trace the example through reference.py.
4. Simulate failure with a local fixture and inspect the traceback.
5. Compare reliability, security and compatibility.
