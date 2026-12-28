# TODO
while True:
    n = eval(input())
    if n == -9999:
        break
    elif n <= 59 and n >= 0:
        gpa = 'E'
    elif n <= 69:
        gpa = 'D'
    elif n <= 79:
        gpa = 'C'
    elif n <= 89:
        gpa = 'B'
    elif n <= 100:
        gpa = 'A'
    print(gpa)