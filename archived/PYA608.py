# TODO
nums = []
for i in range(9):
    nums.append(eval(input()))

largest = max(nums)
li = nums.index(largest)
lr, lc = li // 3, li % 3
smallest = min(nums)
si = nums.index(smallest)
sr, sc = si // 3, si % 3
print(f"Index of the largest number {largest} is: ({lr}, {lc})")
print(f"Index of the smallest number {smallest} is: ({sr}, {sc})")





"""
Index of the largest number _ is: (_, _)
Index of the smallest number _ is: (_, _)
"""