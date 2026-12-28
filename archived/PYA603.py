# TODO
# nums = [3,5,7,8,4]
# nums.sort(reverse=True)
# print(nums)

nums = []
for _ in range(10):
    nums.append(eval(input()))

nums.sort(reverse=True)

for i in range(3):
    print(nums[i], end=" ")