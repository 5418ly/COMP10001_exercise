def aha(minval, maxval):
    r = []
    for i in range(minval, maxval + 1):
        r.append(i**2 % 10)
    return r
    # return [i**2 % 10 for i in range(minval, maxval + 1)]