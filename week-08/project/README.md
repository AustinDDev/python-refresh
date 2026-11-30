# Enterprise IT Automation Platform

## Scope
Combine the inventory manager, health checker, reporting engine, analytics notebook, utility library and mock SDK. Provide a CLI for inventory reconciliation and reporting with dry-run, structured logs and documented exit codes. Use synthetic data exclusively.

## Architecture
CLI -> orchestration -> domain services -> injected inventory and report adapters. Analytics consumes exported synthetic reports. Keep credentials out of source and logs.

## Acceptance criteria
- Import and validate local inventory; retrieve mock remote inventory.
- Report additions, removals and shared assets without destructive actions.
- Classify health and calculate SLA metrics.
- Export JSON or CSV; dry-run never writes.
- Test malformed data, duplicate IDs, transient API failures and empty inputs.
- Build and install reusable package; run CI and document evidence.
- Provide architecture diagram, setup steps, sample output and known limitations.

## Rubric (100 points)
Correctness 25; architecture 15; testing 20; safety 15; analytics 10; packaging and CI 10; documentation 5. Target 80. Safety failures must be fixed regardless of score.
