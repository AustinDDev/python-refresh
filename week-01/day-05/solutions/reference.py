def parse_readings(values):
    good=[]; bad=0
    for v in values:
        try:
            n=float(v)
            if not 0 <= n <= 100: raise ValueError('range')
            good.append(n)
        except (ValueError, TypeError): bad+=1
    return good,bad
