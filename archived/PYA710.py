#TODO
d = {}
while True:
    #Key: (後方有一空白格)
    key = input("Key: ")
    if key == "end":
        break
    #Value: (後方有一空白格)
    value = input("Value: ")
    d[key] = value

sk = input("Search Key: ")
print(sk in d)