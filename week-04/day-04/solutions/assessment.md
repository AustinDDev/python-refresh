# Assessment guidance
1. Data cleaning is a documented transformation, not an opportunity to hide inconvenient records. Copy the input to avoid mutation. Coerce invalid numbers to missing values, record exclusions and normalize categories before grouping.
2. Normalize category labels, coerce minutes to numeric and remove missing or negative durations.
3. Trace the example through reference.py.
4. Use a minimal synthetic fixture and inspect types and intermediate values.
5. Compare reproducibility, readability and performance.
