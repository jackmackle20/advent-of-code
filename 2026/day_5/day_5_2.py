def button_1(val):
    return val // 3

def button_2(val):
    val_ = str(val)

    if len(val_) < 4:
        return int(val_ + '7')
    else:
        return val

def button_3(val):
    val_ = val * 9
    if val_ < 10000:
        return val_
    else:
        return val

def button_4(val):
    val_ = list(str(val))
    for idx, x in enumerate(val_):
        if x == '0':
            val_[idx] = '1'
        s_ = "".join(val_)
    return int(s_)

def button_5(val):
    val_ = str(val)

    if len(val_) < 4:
        return int(val_ + '9')
    else:
        return val

def button_6(val):
    val_ = val * 6
    if val_ < 10000:
        return val_
    else:
        return val
    
def button_7(val):
    if len(str(val)) > 1:
        s = str(val)
        s = s[:-1]
        s_ = int(s)
        return s_
    else:
        return 0
    
def button_8(val):
    val_ = list(str(val))
    for idx, x in enumerate(val_):
        if x == '1':
            val_[idx] = '9'
        s_ = "".join(val_)
    return int(s_)

def button_9(val):
    val_ = int(format(val, 'o'))

    if val_ < 10000:
        return val_
    else:
        return val
    
def press_all(val):
    return button_1(val), button_2(val), button_3(val), button_4(val), button_5(val), button_6(val), button_7(val), button_8(val), button_9(val)

visited = {0}
to_check = [0]

while to_check:
    current = to_check.pop()
    for next in press_all(current):
        if next not in visited:
            visited.add(next)
            to_check.append(next)

ans_b = 0

for i in visited:
    ans_b += i

print(ans_b)



        

