# Python quick reference

- Lists preserve order; sets deduplicate; dictionaries map keys to values.
- `def f(x: int) -> int:` declares a typed function.
- `try/except ValueError` handles expected conversion errors.
- `Path('file').read_text(encoding='utf-8')` reads text.
- `json.loads(text)` decodes JSON; `csv.DictReader` reads tabular records.
- `python -m pytest -q` runs tests; `python -m ruff check path` lints code.
- `python -m build` builds distributions; `python -m twine check dist/*` checks metadata.
- `df.groupby('category').size()` counts Pandas groups.
- Use injected transports, bounded retries and explicit timeouts for SDKs.
