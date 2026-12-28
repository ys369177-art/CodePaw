# TODO
import math

def compute(a, b):
    return math.gcd(a,b)


x, y = eval(input())
m, n = eval(input())
q = y * n
p = x*n + m*y
gcd = compute(p,q)
print(f"{x}/{y} + {m}/{n} = {p/gcd:.0f}/{q/gcd:.0f}")