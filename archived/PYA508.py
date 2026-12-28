# TODO
def compute(x, y):
    if x < y:
        x,y = y,x
    # 確認 x > y
    r = -1
    while True:
        r = x % y
        if r == 0:
            return y
        x = y
        y = r


x, y = eval(input())

print(compute(x,y))