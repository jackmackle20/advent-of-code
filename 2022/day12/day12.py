import os
import sys
from collections import defaultdict
from collections import deque
#first is row, second is column np

with open(os.path.join(os.path.dirname(sys.argv[0]), "day12_input.txt")) as day12_input:
    input = day12_input.read().split("\n")

input = [list(i) for i in input]

h = len(input)
w = len(input[0])

sx, sy = [(i,j) for i in range(h) for j in range(w) if input[i][j] == "S"][0]
ex, ey = [(i,j) for i in range(h) for j in range(w) if input[i][j] == "E"][0]

input[sx][sy] = "a"
input[ex][ey] = "z"

input_int = []
for i in input:
    temp = []
    for j in i:
        _int = ord(j)
        temp.append(_int)
    input_int.append(temp)
    
dst = defaultdict(lambda: 10000)
#part 1
#q = deque([(sx, sy)])

#part 2
q = deque([(i,j) for i in range(h) for j in range(w) if input_int[i][j] == 97])
dirs = [(0,1),(1,0),(0,-1),(-1,0)]

for x,y in q:
    dst[x, y] = 0
    
ans = 1000000

while len(q) > 0:
    cx, cy = q.popleft()
    if (cx, cy) == (ex, ey):
        ans = dst[ex, ey]
        print(ans)
        break
    for dx, dy in dirs:
        nx, ny = cx+dx, cy+dy
        if nx in range(h) and ny in range(w):
            if input_int[cx][cy] >= input_int[nx][ny] - 1:
                ndst = dst[cx, cy] + 1
                if ndst < dst[nx, ny]:
                    q.append((nx,ny))
                    dst[nx,ny] = ndst