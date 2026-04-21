s = "Hello World "
def lenghtoflastword(s):
    i = len(s)-1
    #skip the trailing spaces
    while i >= 0 and s[i] == " ":
        i -= 1
    length = 0
    #count the length of the last word
    while i >= 0 and s[i] != " ":
        length += 1
        i -= 1
    return length
print(lenghtoflastword(s))        