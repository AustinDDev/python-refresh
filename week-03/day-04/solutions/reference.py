def run_batch(assets, operation):
    good=[]; bad=[]
    for asset in assets:
        try:
            good.append(operation(asset))
        except ValueError:
            bad.append(asset)
    return good,bad
