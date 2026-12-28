# TODO
one = 0
two = 0
invalid = 0

for _ in range(5):
    vote = eval(input())
    if vote == 1:
        one += 1
    elif vote == 2:
        two += 1
    else:
        invalid += 1

    print(f"Total votes of No.1: Nami = {one}")
    print(f"Total votes of No.2: Chopper = {two}")
    print(f"Total null votes = {invalid}")

if one > two:
    print("=> No.1 Nami won the election.")
elif two > one:
    print("=> No.2 Chopper won the election.")
else:
    print("=> No one won the election.")

"""
Total votes of No.1: Nami = _
Total votes of No.2: Chopper = _
Total null votes = _

=> No.1 Nami won the election.
=> No.2 Chopper won the election.
=> No one won the election.
"""
