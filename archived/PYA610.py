#TODO
tp = []
for i in range(4):
    tp.append([])
    print(f"Week {i+1}:")
    for d in range(3):
        tp[i].append(eval(input(f"Day {d+1}:")))
sum = 0
count = 0
high = tp[0][0]
low = tp[0][0]
for week in tp:
    for t in week:
        count += 1
        sum += t
        if t > high:
            high = t
        if t < low:
            low = t


print(f"Average: {sum/count:.2f}")
print(f"Highest: {high}")
print(f"Lowest: {low}")
# print(tp)






"""
Week _:
Day _: 
Average: _
Highest: _
Lowest: _
"""