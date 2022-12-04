import os
import sys

with open(os.path.join(os.path.dirname(sys.argv[0]), "day4_input.txt")) as day4_input:
    input = [i.split() for i in day4_input.read().split("\n\n")]
    

def solve_a():
    valid = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"]

    valid_count = 0

    for passport in input:
        common = [i[0:3] for i in passport if i[0:3] in valid]
        if set(common) == set(valid):
            valid_count += 1
    print(valid_count)
    
#solve_a()

def solve_b():
    valid_fields = ["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"]
    valid_vals = {"byr" : [str(i) for i in range(1920, 2003)],
             "iyr" : [str(i) for i in range(2010, 2021)],
             "eyr" : [str(i) for i in range(2020, 2031)],
             "hcl" : ["a", "b", "c", "d", "e", "f"] + [str(i) for i in range(10)],
             "ecl" : ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]}
    
    valid_count = 0
    
    for passport in input:
        common = [i[0:3] for i in passport if i[0:3] in valid_fields]
        
        if set(common) == set(valid_fields):
            valid = []
            
            for field in passport:
                tag = field[0:3]
                value = field[4:]
                
                if tag == "cid":
                    valid.append(True)
                
                elif tag == "hgt":
                    if value[-2:] == "cm" and int(value[:-2]) in [i for i in range(150, 194)]:
                        valid.append(True)
                    elif value[-2:] == "in" and int(value[:-2]) in [i for i in range(59,77)]:
                        valid.append(True)
                    else:
                        valid.append(False)        
                
                elif tag == "pid":
                    if len(value) == 9:
                        valid.append(True)
                    else:
                        valid.append(False)
                
                elif tag in ["byr", "iyr", "eyr", "ecl"]:
                    if value in valid_vals[tag]:
                        valid.append(True)
                    else:
                        valid.append(False)
                
                elif tag == "hcl":
                    if value[0] == "#":
                        for i in list(value[1:]):
                            if i not in valid_vals["hcl"]:
                                valid.append(False)
                            else:
                                valid.append(True)
                    else:
                        valid.append(False)
            
            print(set(valid))
            if set(valid) == {True}:
                valid_count += 1
    
    print(valid_count)
    
solve_b()