def check_service(probe, host):
    return bool(probe(host))
