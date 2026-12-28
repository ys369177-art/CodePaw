# TODO
pokers = []
for _ in range(5):
    n = input()
    if n == 'J':
        n = 11
    elif n == 'Q':
        n = 12
    elif n == 'K':
        n = 13
    elif n == 'A':
        n = 1
    else:
        n = int(n)
    pokers.append(n)
print(sum(pokers))