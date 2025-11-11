import time

plane = [
    '---',
    '---',
    '---'
]

def check_if_won(P):
    for i in range(3):
        if plane[i] == P*3:
            return True
        elif plane[0][i] + plane[1][i] + plane[2][i] == P*3:
            return True
    if plane[0][0] + plane[1][1] + plane[2][2] == P*3:
        return True
    elif plane[0][2] + plane[1][1] + plane[2][0] == P*3:
        return True
    return False

def is_empty(y,x):
    if plane[y][x] == '-':
        return True
    else:
        return False

while True:

    print("\nX turn")
    
    while True:
        i = int(input('choose the column: '))
        j = int(input("choose the row: "))
        if is_empty(i-1,j-1):
            plane[i-1] = plane[i-1][:j-1] + 'X' + plane[i-1][j:]
            break
        else:
            print("You must choose an empty space!")
    
    print('\n')
    for l in plane:
        print(l)
    
    if check_if_won("X"):
        print("X won!")
        break

    print("\nO  turn")
    
    while True:
        i = int(input('choose the column: '))
        j = int(input("choose the row: "))
        if is_empty(i-1,j-1):
            plane[i-1] = plane[i-1][:j-1] + 'O' + plane[i-1][j:]
            break
        else:
            print("You must choose an empty space!")
    
    print('\n')
    for l in plane:
        print(l)
    
    if check_if_won("O"):
        print("O won!")
        break

time.sleep(3)