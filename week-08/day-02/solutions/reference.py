def reconcile(local, remote):
    a=set(local); b=set(remote)
    return {'added':sorted(b-a),'removed':sorted(a-b),'shared':sorted(a&b)}
