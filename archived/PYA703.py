# TODO
strs = tuple()

while True:
    s = input()
    if s == "end":
        break
    strs += (s,)

print(strs)
print(strs[:3])
print(strs[-3:])