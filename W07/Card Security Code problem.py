import re
def check_csc(string):
    if re.search("^[0-9]{3}$",string) != None:
        return True
    return False