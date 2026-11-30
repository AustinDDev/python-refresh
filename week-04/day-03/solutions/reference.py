import numpy as np
def mean_minutes(values):
    a=np.asarray(values,dtype=float)
    a=a[np.isfinite(a)]
    return float(a.mean()) if a.size else None
