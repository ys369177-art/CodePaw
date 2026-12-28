# TODO
while True:
    year = eval(input())
    if year == -9999:
        break

    if year % 400 == 0:
        print(f"{year} is a leap year.")
    elif year % 100 == 0:
        print(f"{year} is not a leap year.")
    elif year % 4 == 0:
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")



"""
_ is a leap year.
_ is not a leap year.
"""
