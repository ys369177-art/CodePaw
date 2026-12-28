# TODO

n = eval(input())
for _ in range(n):
    alphabet = set()
    s = input()
    s = s.lower().replace(' ', '')
    for char in s:
        alphabet.add(char)
    # 也可以直接將字串轉 set
    # set(s.lower().replace(' ', ''))
    if len(alphabet) == 26:
        print(True)
    else: print(False)