# TODO
nums = []
for i in range(1,13):
    nums.append(eval(input()))

sum = 0
for i in range(12):
    print(f"{nums[i]:>3}", end="")
    if (i+1) % 3 == 0:
        print()
    if i % 2 == 0:
        sum += nums[i]

print(sum)