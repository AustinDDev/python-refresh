def parse_timeout(value):
    try:
        n=int(value)
    except (ValueError,TypeError) as exc:
        raise ValueError('invalid timeout') from exc
    if n<=0: raise ValueError('timeout must be positive')
    return n
