with open("day10/day10_input.txt") as day10_input:
    data = day10_input.readlines()

def solve_a(data):
    score = []
    idxs = []

    for idx, line in enumerate(data):
        chunk = []
        for char in line:
            if char in ["(", "{", "[", "<"]:
                chunk.append(char)
            
            elif char == ")" and chunk[-1] == "(":
                chunk.reverse()
                chunk.remove("(")
                chunk.reverse()
            
            elif char == "]" and chunk[-1] == "[":
                chunk.reverse()
                chunk.remove("[")
                chunk.reverse()
                
            elif char == "}" and chunk[-1] == "{":
                chunk.reverse()
                chunk.remove("{")
                chunk.reverse()
                
            elif char == ">" and chunk[-1] == "<":
                chunk.reverse()
                chunk.remove("<")
                chunk.reverse()
            
            else:
                if char == ")":
                    score.append(3)
                    idxs.append(idx)
                elif char == "]":
                    score.append(57)
                    idxs.append(idx)
                elif char == "}":
                    score.append(1197)
                    idxs.append(idx)
                elif char == ">":
                    score.append(25137)
                    idxs.append(idx)
                break
    
    return sum(score), idxs

uncorrupted_idxs = []

for i in range(102):
    if i not in solve_a(data)[1]:
        uncorrupted_idxs.append(i)

final_chunks = []

for i in uncorrupted_idxs:
    line = data[i]
    chunk = []
    
    for char in line:
        if char in ["(", "{", "[", "<"]:
            chunk.append(char)
        
        elif char == ")" and chunk[-1] == "(":
            chunk.reverse()
            chunk.remove("(")
            chunk.reverse()
        
        elif char == "]" and chunk[-1] == "[":
            chunk.reverse()
            chunk.remove("[")
            chunk.reverse()
            
        elif char == "}" and chunk[-1] == "{":
            chunk.reverse()
            chunk.remove("{")
            chunk.reverse()
            
        elif char == ">" and chunk[-1] == "<":
            chunk.reverse()
            chunk.remove("<")
            chunk.reverse()

    final_chunks.append(chunk)

scores = []

for i in final_chunks:
    score = 0
    for char in list(reversed(i)):
        score = score*5
        
        if char == "(":
            score += 1
        elif char == "[":
            score += 2
        elif char == "{":
            score += 3
        elif char == "<":
            score += 4
    
    scores.append(score)
    
scores.sort()
print(scores[int(len(scores)/2 -.5)])
        