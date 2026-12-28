# TODO
ssn = input()
l = [3,2,4]
valid = True
try:
    parts = ssn.split('-')
    # print(parts)
    for i in range(3):
        if len(parts[i]) != l[i]:
            valid = False
            break
        parts[i] = int(parts[i])
except:
    valid = False

if valid == True:
    print("Valid SSN")
else:
    print("Invalid SSN")

"""
Valid SSN
Invalid SSN
"""