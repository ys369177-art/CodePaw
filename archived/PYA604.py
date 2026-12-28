# TODO
nums = []
for _ in range(10):
    nums.append(eval(input()))

count = {}
for n in nums:
    if n not in count:
        count[n] = 0
    count[n] += 1

max_count = 0
for key, value in count.items():
    if value > max_count:
        max_count = value
        mode = key

print(mode)
print(max_count)