# TODO
nums = []
for _ in range(10):
    nums.append(eval(input()))
nums.remove(max(nums))
nums.remove(min(nums))

mean = sum(nums) / len(nums)
print(f"{sum(nums)}")
print(f"{mean:.2f}")