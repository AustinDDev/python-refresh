def classify(values):
    return ['critical' if x >= 90 else 'warning' if x >= 75 else 'healthy' for x in values]
