with open("day8/day8_input.txt") as day8_input:
    data = day8_input.readlines()
    
data = [i.split() for i in data]

def solve_a(data):
    data_lens = []
    data_lens_output = []

    for i in data:
        temp_list = []
        
        for j in i:
            temp_list.append(len(j))
            
        data_lens.append(temp_list)
        data_lens_output.append(temp_list[-4:])

    flat_dlo = [x for i in data_lens_output for x in i]

    d = {x: flat_dlo.count(x) for x in set(flat_dlo)}
    
    ans_a = d[2] + d[4] + d[3] + d[7]

    return ans_a

def solve_b(data):
    infos = []
    for index, i in enumerate(data):
        temp_list = []
        temp_chars = {1 : None,
                      4 : None,
                      7 : None,
                      8 : None}
        
        for j in i:
            characters = list(j)
            element_len = len(j)
            
            if element_len == 2:
               number = 1
               temp_chars[1] = characters
            elif element_len == 4:
                number = 4
                temp_chars[4] = characters
            elif element_len == 3:
                number = 7
                temp_chars[7] = characters
            elif element_len == 7:
                number = 8
                temp_chars[8] = characters
            else:
                number = None  
                
            info = {"char" : characters,
                    "len" : element_len,
                    "number" : number}
            
            temp_list.append(info)
        
        for i in temp_list:
            #find 9, 0, 6
            if i["len"] == 6:
                if all(j in i["char"] for j in temp_chars[4]):
                    i["number"] = 9 
                else: 
                    if all(j in i["char"] for j in temp_chars[1]):
                        i["number"] = 0
                        
                    else:
                        i["number"] = 6
                        
            #find 2, 3, 5
            if i["len"] == 5:
                if all(j in i["char"] for j in temp_chars[1]):
                    i["number"] = 3
                else:
                    x = [j in i["char"] for j in temp_chars[4]]
                    if sum(x) == 3:
                        i["number"] = 5
                    else:
                        i["number"] = 2
        
        infos.append(temp_list)
    
    ans_b = 0
    for i in infos:
        output = ""
        for j in i[-4:]:
            output += str(j["number"])
        
        output_int = int(output)
        ans_b += output_int
        
    return ans_b

