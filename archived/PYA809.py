# TODO
pwd = input()
a = len(pwd) >= 8
b = pwd.isalnum()
c = 0
for char in pwd:
    if char.isupper():
        print(char)
        c = 1
        break
if a and b and c:
    print("Valid password")
else:
    print("Invalid password")



"""
Valid password
Invalid password
"""