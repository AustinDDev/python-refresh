def health_summary(readings):
    values=list(readings)
    return {'count':len(values),'average':sum(values)/len(values) if values else None}
