import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day7_input.txt")) as day7_input:
    input = day7_input.read().split("\n")
    
dirs = {}
path = ""

for line in input:
    if line[0] == "$":
        s, cmd, *args = line.split(" ")
        if cmd == "cd":
            args_len = len(args)
            if args[0] != "..":
                if args[0] == "/":
                    path = "root/"

                else:
                    path += args[0] +"/"
                    #print(path)
            else:
                path = "/".join(path.split("/")[:-2]) + "/"
                       
    else:
        size, name = line.split(" ")
        if size != "dir":
            dirs[path + name] = int(size)
            
unique_dirs = []
lens = []
for i in dirs:
    _dirs = i.split("/")[:-1]
    lens.append(len(_dirs))
    if _dirs not in unique_dirs:
        unique_dirs.append(_dirs)

    for j in range(max(lens)):
        more_dirs = i.split("/")[:-j]
        if len(more_dirs) > 0:
            if more_dirs not in unique_dirs:
                unique_dirs.append(more_dirs)

sums = []
for i in unique_dirs:
    sum = 0
    for j in dirs.items():
        if i == j[0].split("/")[0:len(i)]:
            sum += j[1]
    sums.append(sum)
    
ans_a = 0
for i in sums:
    #print(i)
    if i <= 100000:
        ans_a += i

print(ans_a)

total_usage = 0
for i in dirs.items():
    if unique_dirs[0] == j[0].split("/")[0:1]:
        total_usage += i[1]

sums.sort()      
for i in sums:
    if total_usage - i <= 40000000:
        print(i)
        break