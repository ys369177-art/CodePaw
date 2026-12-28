text = ''

with open("write.txt", "w", encoding="utf-8") as f:
    for _ in range(5):
        text += input() + '\n'
    f.write(text)