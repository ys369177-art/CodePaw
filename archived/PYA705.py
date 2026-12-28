# TODO

set1 = set()
set2 = set()
set3 = set()

print("Input to set1:")
for _ in range(5):
    n = eval(input())
    set1.add(n)

print("Input to set2:")
for _ in range(3):
    n = eval(input())
    set2.add(n)

print("Input to set3:")
for _ in range(9):
    n = eval(input())
    set3.add(n)


print(f"set2 is subset of set1: {set2 <= set1}")
print(f"set3 is superset of set1: {set3  >= set3}")

"""
set2 is subset of set1: _
set3 is superset of set1: _
"""