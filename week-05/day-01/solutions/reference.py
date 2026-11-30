def normalize_hostname(value: str) -> str:
    result=value.strip().lower()
    if not result: raise ValueError('empty hostname')
    return result
