def is_capital(arg1, arg2):
    dcaps = {
        "New South Wales": "Sydney",
        "Queensland": "Brisbane",
        "South Australia": "Adelaide",
        "Tasmania": "Hobart",
        "Victoria": "Melbourne",
        "Western Australia": "Perth"
    }
    try:
        if dcaps[arg1] == arg2:
            return True
    except KeyError:
        return False
    else:
        return False
