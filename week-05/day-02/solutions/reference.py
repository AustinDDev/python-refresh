def public_names(names):
    return sorted(n for n in names if not n.startswith('_'))
