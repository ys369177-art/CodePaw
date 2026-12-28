# TODO

nums = []

while True:
    n = eval(input())
    if n == -9999:
        break
    nums.append(n)

nums = set(nums)
print(f"Length: {len(nums)}")
print(f"Max: {max(nums)}")
print(f"Min: {min(nums)}")


"""
Length: _
Max: _
Min: _
Sum: _
"""