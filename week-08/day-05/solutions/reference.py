def release_ready(checks):
    return all(checks.get(k) is True for k in ('tests','docs','security','build'))
