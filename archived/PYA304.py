# TODO

a = eval(input())
five_sum = 0

for i in range(1,a+1):
    if i % 5 == 0:
        five_sum += i

print(five_sum)