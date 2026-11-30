def disk_percent(used: float, total: float) -> float:
    if total <= 0 or not 0 <= used <= total: raise ValueError('invalid capacity')
    return 100 * used / total
