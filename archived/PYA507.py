# TODO

def compute(n):
    if n <= 1: return "Not Prime"
    result = "Prime"
    for i in range(2, n):
        if n % i == 0:
            result = "Not Prime"
            break

    return result
    


n = eval(input())
print(compute(n))

"""
Prime
Not Prime
"""