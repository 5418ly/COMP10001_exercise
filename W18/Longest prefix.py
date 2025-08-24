def longest_prefix(word1, word2):
    i=max(len(word1),len(word2))
    if i ==0:
        return ""
    if word1[0:i] == word2[0:i]:
        return word1[0:i]
    else:
        return longest_prefix(word1[0:i-1], word2[0:i-1])
# print(longest_prefix("python", "pythagoras"))