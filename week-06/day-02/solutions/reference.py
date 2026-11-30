def auth_headers(token: str):
    if not token.strip(): raise ValueError('missing token')
    return {'Authorization':f'Bearer {token}'}
