def format_asset(asset_id: str, hostname: str) -> str:
    """Return a human-readable asset label without modifying its values."""
    return f'{asset_id}: {hostname}'
