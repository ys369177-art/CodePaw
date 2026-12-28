# TODO
n = eval(input())

for i in range(1, n+1):
    for j in range(1, n+1):
        print(f"{i:<2}{'*':<2}{j:<2}{'=':<2}{i*j:<4}", end="")
    print()