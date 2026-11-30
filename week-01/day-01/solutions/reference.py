def cpu_percent(value):
    import math; n = float(value); return n if math.isfinite(n) and 0 <= n <= 100 else None
