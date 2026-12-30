import random
#     s w g 
res=[["DRAW","WIN","LOSE"],
    ["LOSE","DRAW","WIN"],
    ["WIN","LOSE","DRAW"]]
computer=[0,1,2]
print("WELCOME TO THE GAME...")
print('Press "S" for Snake , "W" for Water , "G" for Gun')


def game():
        comp_ip=random.choice(computer)
        if comp_ip==0:
            choice="Snake"
        elif comp_ip==1:
                choice="Water"
        else:
                choice="Gun"

        print(f"Computer's choice is : {choice}")
        if user_ip=="S":
            r=0
            print(res[r][comp_ip])
        if user_ip=="W":
            r=1
            print(res[r][comp_ip])
        if user_ip=="G":
                r=2
                print(res[r][comp_ip])
while True:
    user_ip_l=input("enter your move or 'QUIT':")
    user_ip=user_ip_l.upper()
    if user_ip=="S" or user_ip=="W" or user_ip=="G":
        game()
    elif user_ip=="QUIT":
        print("You have quited...")
        break
    else:
        print("Invalid input.")