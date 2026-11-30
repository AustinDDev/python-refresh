def hosts(values):
    return sorted({v.strip().lower() for v in values if v.strip()})
