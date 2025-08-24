def mutual_friends(arg1, arg2):
    return len(set(arg1) & set(arg2))
# print(mutual_friends(["Bob", "Joe"],["Bob", "Joe"]))
    