def longest_sentence_length(txt):
    sten=txt.split(". ")
    lenth=[]
    if txt == "" or txt == "." or txt == " ":
        return 0
    for key in range(0,len(sten)):
        lenth.append(len(sten[key].split(" ")))
    return max(lenth)

# my_string = 'a.'
# print(longest_sentence_length(my_string))