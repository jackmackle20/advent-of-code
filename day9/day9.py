import numpy as np 

with open("day9/day9_input.txt") as day9_input:
    data = day9_input.readlines()
    
data = [x.split() for x in data]
data = np.array(data)

def solve_a(data):
    low_points = []
    risk_level = 0

    for i in range(100):
        row = data[i][0]
        for j in range(100):
            target = int(row[j])
            if j == 99:
                ad_right = 10
            else:
                ad_right = int(row[j+1])
            if j == 0:
                ad_left = 10
            else:
                ad_left = int(row[j-1])
            if i == 0:
                ad_top = 10
            else:
                ad_top = int(data[i-1][0][j])
            if i == 99:
                ad_bottom = 10
            else:
                ad_bottom = int(data[i+1][0][j])
                
            if all([target < i for i in [ad_right, ad_left, ad_bottom, ad_top]]):
                low_points.append([i, j])
                risk_level += 1 + target
    
    return risk_level, low_points

low_points = solve_a(data)[1]

_data = np.genfromtxt("day9/day9_input.txt", delimiter=1, dtype=int)


class Basin:
    def __init__(self):
        self.basin_size_temp = 1
        self.coordinates = []
        
    def find_basin(self, x, y):
        self.coordinates.append(str(x)+str(y))
        
        if x != 99:
            ad_right = _data[y][x+1]
        else:
            ad_right = -1
        
        if x != 0:
            ad_left = _data[y][x-1]
        else:
            ad_left = -1
            
        if y != 0:
            ad_top = _data[y-1][x]
        else:
            ad_top = -1
        
        if y != 99:
            ad_bottom = _data[y+1][x]
        else:
            ad_bottom = -1
        
        #print(f"data: {_data[y][x]}")    
        #print(f"ad_right: {ad_right}")
        #print(f"ad_left: {ad_left}")
        #print(f"ad_top: {ad_top}")
        #print(f"ad_bottom: {ad_bottom}")
        #print(self.basin_size_temp)
        
        #print(_data[y][x])
        if ad_right > _data[y][x] and ad_right != 9:
            self.basin_size_temp += 1
            self.find_basin(x+1, y)
            #print(f"ad_right: {ad_right}")
            #print(_data[y][x])
            
        if ad_left > _data[y][x] and ad_left != 9:
            self.basin_size_temp += 1
            self.find_basin(x-1, y)
            #print(f"ad_left: {ad_left}")
            #print(_data[y][x])
            
        if ad_top > _data[y][x] and ad_top != 9:
            self.basin_size_temp += 1
            self.find_basin(x, y-1)
            #print(f"ad_top: {ad_top}")
            #print(_data[y][x])
            
        if ad_bottom > _data[y][x] and ad_bottom != 9:
            self.basin_size_temp += 1
            self.find_basin(x, y+1)
            #print(f"ad_bottom: {ad_bottom}")
            #print(_data[y][x])
        
#basin = basin()
#basin.find_basin(low_points[0][1], low_points[0][0])
#print(basin.basin_size_temp)

"""
print(low_points[8])
basin = Basin()
basin.find_basin(low_points[8][1], low_points[8][0])
print(basin.basin_size_temp)
print(len(set(basin.coordinates)))
#print(_data[0])"""

sizes = []

for i, j in low_points:
    basin = Basin()
    basin.find_basin(j, i)
    sizes.append(len(set(basin.coordinates)))

sizes.sort()
print(sizes[-3]*sizes[-2]*sizes[-1])


    
    
    





    
    
            
    

