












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


















        