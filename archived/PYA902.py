with open("PYD902_read.txt", "r", encoding="utf-8") as f:
    nums = f.read().split()
    nums = [int(n) for n in nums]
    print(sum(nums))

