from termcolor import colored
from time import sleep
player ,computer = "X","O"
board  = list(range(1,10))
WaysTOwin = ((0,1,2),(3,4,5),(6,7,8,),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
LastTry =((1,3,7,9),(5,),(2,4,6,8))
def has_empty_scape():
    return board.count("X")+board.count("O")!=9




def print_board():
    i = 1 
    for j in board:
        if j =="X":
            print(colored(f"[{j}]","red"),end=" ")
        elif j=="O":
            print(colored(f"[{j}]","blue"),end= " ")
        else:
            print(f"[{j}]",end=" ")
        if  i%3==0:
            print("\n","\n")
        
        i+=1


def make_move(brd,ply,mv ,undo=False):
    if can_move(brd ,mv):
        brd[mv-1] = ply
        win =is_winner(brd,ply)
        if undo:
            brd[mv-1]=mv
        return True ,win
    return False,False


def is_winner(brd,ply):
    win = True
    #default it will be change after conditions
    for tup in WaysTOwin:
        win = True
        for i in tup:
            if brd[i] != ply:
                win = False
                break
        if win:
            break
    return win






def can_move(brd,mv):
    if mv in range(1,10) and isinstance(brd[mv-1] ,int):
        return True
    return False






def computer_move():
    # computer can win??
    sleep(1)
    mv=-1
    for i in range(1,10):
        if make_move(board , computer ,i,True)[1]:
            mv =i
            break
#in ths section we try to send one number each time and chek if we can move --> and can be winner by checking past action
# [1] use it cuse of the make_move return two value and seccond one is  neccesery!

# computer can make him lose ?
    if mv == -1:
        for j in range(1,10):
            if make_move(board , player ,j,True)[1]:
                mv  =j
                break
  
    # making tuple again
        if mv==-1:
            for tup in LastTry:
                for j in tup:
                    if can_move(board,j):
                        mv  =j
                        break
    return make_move(board,computer,mv)
    # here real act will aplly !





print("player: X\nComputer: O\n")
while has_empty_scape():
    print_board()
    move = int(input("Enetr Your Move(1-9):"))
    moved ,won = make_move(board,player,move)
    if not moved :
        print("invallid move\nTry again\n")
        continue
    if won:
        print(colored("You Win!", "green"))
        break
    
    elif computer_move()[1]:
        print(colored("You Lose!", "red"))
        break
    
















