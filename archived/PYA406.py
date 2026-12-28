# TODO
while True:
    height = eval(input())
    if height == -9999:
        break
    weight = eval(input())

    bmi = weight / (height/100)**2
    if bmi < 18.5:
        state = "under weight"
    elif bmi < 25:
        state = "normal"
    elif bmi < 30:
        state = "over weight"
    else:
        state = "fat"
    print(f"BMI: {bmi:.2f}")
    print(f"State: {state}")



"""
fat
over weight
normal
under weight
BMI: _
State: _
"""