with open("2026/day_2/day_2_input.txt") as input:
    input = list(input.read())

counts = {'r': 0,
          'o': 0,
          'y': 0,
          'g': 0,
          'b': 0,
          'v': 0
          }

colours = set(input)


for i in input:
    counts[i] = counts.get(i, 0) + 1

dist = 0

for k, v in counts.items():
    if v == 0:
        continue
    if k == 'r':
        dist += 6 * v
    else:
        dist += 6 * (v - 1)


base = ['r', 'o', 'y', 'g', 'b', 'v']
order = ['v', 'b', 'g', 'y', 'o'] 
cur = 'r'
    
for c in order:
    if counts[c] == 0:
        continue
    dist += (base.index(c) - base.index(cur)) % 6
    cur = c

print(dist)