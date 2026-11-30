def get_json(transport, path):
    status, payload = transport(path, timeout=5)
    if not 200 <= status < 300:
        raise RuntimeError(f'HTTP {status}')
    return payload
