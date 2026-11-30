def active_hosts(records: list[dict]) -> list[str]:
    return sorted(r['hostname'] for r in records if r['active'])
