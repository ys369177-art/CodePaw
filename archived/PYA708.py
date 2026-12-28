#TODO
d1 = {}
d2 = {}

print("Create dict1")
while True:
    #Key: (後方有一空白格)
    key = input("Key: ")
    if key == "end":
        break
    #Value: (後方有一空白格)
    value = input("Value: ")
    d1[key] = value

print("Create dict2")
while True:
    #Key: (後方有一空白格)
    key = input("Key: ")
    if key == "end":
        break
    #Value: (後方有一空白格)
    value = input("Value: ")
    d2[key] = value

d = d1 | d2
for k, v in sorted(d.items()):
    print(f"{k}: {v}")