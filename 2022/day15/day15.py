import os
import sys
import numpy as np
import re
import functools

with open(os.path.join(os.path.dirname(sys.argv[0]), "day15_input.txt")) as day15_input:
    input = day15_input.read().split("\n")

input = [i.split(" ") for i in input]

sensors = []
beacons = []

for line in input:
    sensors.append((int(line[2][2:-1]), int(line[3][2:-1])))
    beacons.append((int(line[-2][2:-1]), int(line[-1][2:])))
    
def part_a():

    #test v input
    y = 2000000
    min_x = -5000000
    max_x = 5000000

    positions = []
        
    for sensor, beacon in zip(sensors, beacons):
        print(sensor)
        dst_b = abs(sensor[0] - beacon[0]) + abs(sensor[1] - beacon[1])
        for i in range(min_x, max_x):
            dst_y10 = abs(sensor[0] - i) + abs(sensor[1] - y)
            if dst_y10 <= dst_b:
                positions.append(i)

    print(len(set(positions)) - 1) 

def part_b():
    min = -5000000
    max = 5000000
    
    positions = []

    for x in range(-100, 100):
        for y in range(-100, 100):
            positions.append((x,y))
    
    for sensor, beacon in zip(sensors, beacons):
        print(sensor)
        dst_b = abs(sensor[0] - beacon[0]) + abs(sensor[1] - beacon[1])
        for x in range(min, max):
            for y in range(min, max):
                dst_pos = abs(sensor[0] - x) + abs(sensor[1] - y)
                
                if dst_pos <= dst_b:
                    try:
                        positions.remove((x, y))
                    except:
                        pass
    
    for position in positions:
        if 0 <= position[0] <= 20:
            if 0 <= position[1] <= 20:
                print((position[0] * 4000000) + position[1])
                        
part_b()
    