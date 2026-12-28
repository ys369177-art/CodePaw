# TODO
nums = []
while True:
    n = eval(input())
    if n == 9999:
        break
    nums.append(n)
print(min(nums))