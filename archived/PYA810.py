# TODO
n = eval(input())
for _ in range(n):
    nums = input().split()
    nums = [float(n) for n in nums]
    print(f"{max(nums) - min(nums):.2f}")