def long_high_word(a):
    if len(a) == 1:
        return a[0]
    if len(sorted(a,key=len)[-1]) == len(sorted(a,key=len)[-2]):
        return max(sorted(a,key=len)[-1],sorted(a,key=len)[-2])
    else:
        return sorted(a,key=len)[-1]
