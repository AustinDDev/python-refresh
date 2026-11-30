def sla_summary(minutes, target):
    values=list(minutes)
    return {'total':len(values),'within':sum(v<=target for v in values)}
