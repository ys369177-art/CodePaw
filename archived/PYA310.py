# TODO
n = eval(input())
sums = 0
for i in range(2, n+1):
    sums += 1/((i-1)**0.5+i**0.5)
print(f"{sums:.4f}")