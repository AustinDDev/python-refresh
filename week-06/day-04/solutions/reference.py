def request_with_retry(operation, sleep, attempts=3):
    if attempts<1: raise ValueError('attempts must be positive')
    for i in range(attempts):
        result=operation()
        if result[0] not in (429,503) or i==attempts-1: return result
        sleep(2**i)
