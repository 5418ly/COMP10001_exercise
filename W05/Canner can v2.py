import re
def canner_can2(item):
    """" canner_can takes a string item (assumed to be an animal) and returns a string containing an important question about the animal """
    # write your code here
    if re.match("^[aeiouAEIOU]",item) == None :
        return "Can you can a {} as a canner can can a can?".format(item)
    else:
        return "Can you can an {} as a canner can can a can?".format(item)