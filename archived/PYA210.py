side1 = eval(input())
side2 = eval(input())
side3 = eval(input())

#TODO
max_side = max(side1, side2, side3)
other_sides = sum([side1, side2, side3]) - max_side
if other_sides > max_side:
    print(max_side + other_sides)
else:
    print("Invalid")


"""
Invalid
"""