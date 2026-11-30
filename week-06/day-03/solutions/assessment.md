# Assessment guidance
1. Pagination limits response size. A cursor is opaque; do not construct it yourself. Detect repeated cursors and cap requests to prevent infinite loops. A missing next cursor marks completion under this contract.
2. Collect items from cursor-based pages, stop at None, reject repeated cursors and enforce a page limit.
3. Trace the example through reference.py.
4. Simulate failure with a local fixture and inspect the traceback.
5. Compare reliability, security and compatibility.
