x = 1

def recursion(x):
    if x < 5:
        print(x)
        x += 1
        recursion(x)
        
    
    
recursion(x)