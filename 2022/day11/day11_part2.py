import os
import sys
import numpy as np

#from math import lcm

with open(os.path.join(os.path.dirname(sys.argv[0]), "day11_input.txt")) as day11_input:
    input = day11_input.read().split("\n\n")
    
lcm = 9699690
    
class Monkey():
    def __init__(self, items, operation, test):
        self.items = items
        self.operation = operation
        self.test = test
        self.inspect_count = 0
    
    def round(self, idx):
        if self.operation[0] == "*":
            if self.operation[1] != "old":
                val = self.items[idx] * int(self.operation[1])
            else:
                val = self.items[idx] * self.items[idx]
        else:
            if self.operation[1] != "old":
                val = self.items[idx] + int(self.operation[1])
            else:
                val = self.items[idx] + self.items[idx]

        if val % self.test["div"] == 0:
            dir = self.test["t"]
        else:
            dir = self.test["f"]
        
        return val % lcm, dir
    
monkeys = []        

for i in input:
    lines = [j for j in i.split("\n")]
    items = [j for j in lines[1].split(" ")][4:]
    items = [int(j[0:2]) for j in items]
    
    operation = lines[2][23:]
    operation = [j for j in operation.split(" ")]
    
    test = {}
    test["div"] = int(lines[3].split(" ")[-1])
    test["t"] = int(lines[4].split(" ")[-1])
    test["f"] = int(lines[5].split(" ")[-1])
    
    monkeys.append(Monkey(items, operation, test))   

for round in range(10000):
    for idx, i in enumerate(monkeys):
        inspect_count = len((monkeys[idx].items))
        monkeys[idx].inspect_count += inspect_count
        if inspect_count != 0:
            remove = []
            for j in range(inspect_count):
                remove.append(monkeys[idx].items[j])
                val, dir = monkeys[idx].round(j)
                monkeys[dir].items.append(val)

            for x in remove:
                monkeys[idx].items.remove(x)

inspected_items = [i.inspect_count for i in monkeys]
inspected_items.sort()
print(inspected_items[-2] * inspected_items[-1])