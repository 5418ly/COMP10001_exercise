def basenum(num1, base):
    for digits in str(num1):
        if int(digits) >= base:
            return False
    return True
