# TODO
n = eval(input())

for _ in range(n):
    s = input()
    digit_sum = 0
    for d in s:
        digit_sum += int(d)
    print(f"Sum of all digits of {s} is {digit_sum}")



"""
Sum of all digits of _ is _
"""