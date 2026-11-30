# Assessment guidance
1. argparse generates help and validates required arguments. Accept argv explicitly so tests never depend on the shell. Keep parsing separate from execution; dry-run must prevent writes.
2. Parse --input and --output required paths and an optional --dry-run flag.
3. Trace the example through reference.py.
4. Reproduce a failure using a minimal fixture and inspect the traceback.
5. Compare maintainability, side effects and error handling.
