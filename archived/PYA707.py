# TODO
x = set()
y = set()

print("Enter group X's subjects:")
while True:
    subject = input()
    if subject == "end":
        break
    x.add(subject)

print("Enter group Y's subjects:")
while True:
    subject = input()
    if subject == "end":
        break
    y.add(subject) 

print(sorted(x | y))
print(sorted(x & y))
print(sorted(y - x))
print(sorted(x ^ y))