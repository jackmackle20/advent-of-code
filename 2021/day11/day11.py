import numpy as np

def clean_input():
    with open("day11/day11_input_test.txt") as day10_input:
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

def flash_adjacent(data):
    indices = zip(*np.where(data > 9))
    
    for y, x in indices:
        try:
            data[y - 1, x - 1] = data[y - 1, x - 1] + 1 #top_left
        except:
            pass
        
        try: 
            data[y - 1, x] = data[y - 1, x] + 1 #top_middle
        except:
            pass
        
        try:
            data[y - 1, x + 1] = data[y - 1, x + 1] + 1 #top_right
        except:
            pass
        
        try:       
            data[y, x - 1] = data[y, x - 1] + 1 #left
        except:
            pass
        
        try:
            data[y, x + 1] = data[y, x + 1] + 1 #right
        except:
            pass
        
        try:
            data[y + 1, x - 1] = data[y + 1, x - 1] + 1 #bottom_left
        except:
            pass
        
        try:
            data[y + 1, x] = data[y + 1, x] + 1 #bottom_middle
        except:
            pass
        
        try:
            data[y + 1, x + 1] = data[y + 1, x + 1] + 1 #bottom_right
        except:
            pass
    
    #data = np.where(data > 9, 0, data)
    
    return data

for i in range(2):
    data = data + 1
    data = flash_adjacent(data)
    print(data)
    
    
    

  

