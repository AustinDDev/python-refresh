from collections import Counter
def summarize(records):
    return dict(sorted(Counter(r['status'] for r in records).items()))
