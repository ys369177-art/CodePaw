# TODO
r = eval(input())
c = eval(input())

nums = []
for i in range(r):
    nums.append([])
    for j in range(c):
        nums[i].append(j - i)

def compute(nums):
    for row in nums:
        for e in row:
            print(f"{e:>4}", end="")
        print()
compute(nums)
    