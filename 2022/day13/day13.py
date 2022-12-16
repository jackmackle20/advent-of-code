import os
import sys
import numpy as np
import re
import functools

with open(os.path.join(os.path.dirname(sys.argv[0]), "day13_input.txt")) as day13_input:
    input = day13_input.read().split("\n\n")
    
input = [i.split("\n") for i in input]
_input = []
_input_2 = []

for i in input:
    temp = []
    _input.append(temp)
    for j in i:
        temp.append(eval(j))
        _input_2.append(eval(j))

def compare(left, right):
    if isinstance(left, int) and isinstance(right, int):
        if left == right:
            return None
        else:
            return left < right
        
    elif isinstance(left, int) and isinstance(right, list):
        return compare([left], right)
    
    elif isinstance(left, list) and isinstance(right, int):
        return compare(left, [right])
    
    elif isinstance(left, list) and isinstance(right, list):
        if left == right:
            return None
        elif left == []:
            return True
        elif right == []:
            return False
        else:
            check_first = compare(left[0], right[0])
            if check_first in (True, False):
                return  check_first
            else:
                return compare(left[1:], right[1:])
                 
ans_a = 0

for idx, packet in enumerate(_input):
    check = compare(packet[0], packet[1])
    if check == True:
        ans_a += 1 + idx
        
#print(ans_a)

input_2 = _input_2 + [[[2]], [[6]]] 

def compare_2(left, right):
    if left == right:
        return 0
    elif compare(left, right):
        return -1
    else:
        return 1
    
sorted_packets = sorted(input_2, key=functools.cmp_to_key(compare_2))
print((sorted_packets.index([[2]]) + 1) * (sorted_packets.index([[6]]) + 1))
print(sorted_packets.index([[2]]))
print(sorted_packets.index([[6]]))

print(len(sorted_packets))


assert compare(1, 2) == True
assert compare([1,2], [1,1]) == False
assert compare([1,1], [1,1]) == None
assert compare([[[]]], [[]]) == False
assert compare([1,[2,[3,[4,[5,6,7]]]],8,9], [1,[2,[3,[4,[5,6,0]]]],8,9]) == False