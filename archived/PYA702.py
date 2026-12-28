# TODO

t1 = tuple()
t2 = tuple()
print("Create tuple1:")
while True:
    n = eval(input())
    if n == -9999:
        break
    t1 += (n,)

print("Create tuple2:")
while True:
    n = eval(input())
    if n == -9999:
        break
    t2 += (n,)


print(f"Combined tuple before sorting: {t1+t2}")
print(f"Combined tuple before sorting: {sorted(t1+t2)}")


"""
Combined tuple before sorting: _
Combined list after sorting: _
"""
