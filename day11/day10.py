import numpy as np

def clean_input():
    with open("day11/day11_input.txt") as day10_input:
        data = day10_input.read().splitlines()

    data = [list(i) for i in data]

    num_data = []

    for i in data:
        temp = []
        
        for j in i:
            temp.append(int(j))

        num_data.append(temp)
        
    data = np.array(num_data)
    
    return data

data = clean_input()
    
for i in range(2):
    data = data + 1
    
    print([i for i in data >= 9])
    

    
