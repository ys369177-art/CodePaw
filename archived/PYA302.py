# TODO
a = eval(input())
b = eval(input())
evens_sum = 0
if a % 2 != 0:
    a += 1
for n in range(a, b+1, 2):
    evens_sum += n

print(evens_sum)