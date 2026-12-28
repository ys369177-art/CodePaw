# TODO


"""
The _ student:
Student _
#Sum _
#Average _
"""
nos = ['1st', '2nd', '3rd']
sums = []
means = []

def mean_score(no):
    print(f"The {no} student:")
    nums = []
    for _ in range(5):
        nums.append(eval(input()))
    mean = sum(nums) / len(nums)
    sums.append(sum(nums))
    means.append(mean)

for s in nos:
    mean_score(s)

for i in range(3):
    print(f"Student {i+1}")
    print(f"#Sum {sums[i]}")
    print(f"#Average {means[i]:.2f}")
