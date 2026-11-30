def fetch_assets(transport):
    status, payload = transport('/assets')
    if status != 200:
        raise RuntimeError(f'HTTP {status}')
    if not isinstance(payload,list):
        raise ValueError('expected list')
    return payload
