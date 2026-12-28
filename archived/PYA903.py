s = ''
with open("PYD903_data.txt", "a", encoding="utf-8") as f:
    for _ in range(5):
        s += "\n" + input()
    f.write(s)

print("Append completed!")
print('Content of "data.txt":')
with open("PYD903_data.txt", "r", encoding="utf-8") as f:
    print(f.read())

# TODO