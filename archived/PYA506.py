# TODO
def compute(a,b,c):
    f = b**2 - 4*a*c
    if f < 0:
        print("Your equation has no root.")
    elif f == 0:
        root = -b / (a*2)
        print(root)
    else:
        root = (-b + f) / (a*2)
        root2 = (-b - f) / (a*2)
        print(root, root2, sep=", ")
a = eval(input())
b = eval(input())
c = eval(input())

compute(a,b,c)

"""
Your equation has no root.
"""