n = []
h = []
w = []

with open("PYD904_read.txt","r") as f:
   for line in f:
      print(line)
      info = line.split()
      n.append(info[0])
      h.append(int(info[1]))
      w.append(int(info[2]))

tallest = max(h)
ti = h.index(tallest)
heaviest = max(w)
hi = w.index(heaviest)

print(f"Average height: {sum(h)/len(h):.2f}")
print(f"Average weight: {sum(w)/len(w):.2f}")
print(f"The tallest is {n[ti]} with {tallest:.2f}cm")
print(f"The heaviest is {n[hi]} with {heaviest:.2f}kg")
"""
Average height: _
Average weight: _
The tallest is _ with _cm
The heaviest is _ with _kg
"""