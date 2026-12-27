''''
1 = snake
-1 = water 
0 = gun

'''
import random

compChoice = random.choice([-1, 0, 1])
you = input("Enter your choice: ")
dict = {"s" :1, "w":-1, "g":0}
reversedict = {1:"snake",0:"gun",-1:"water"}
# reverseDict = {"water":-1,"gun":0,"snake":1}
playerChoice = dict[you] 

print(f"you choice {reversedict[playerChoice]} \nOpponet choice {reversedict[compChoice]}")

if(compChoice == playerChoice):
    print("game is Draw")
else:
    if(compChoice == -1 and playerChoice == 1):
        print("you win")
    elif(compChoice == -1 and playerChoice == 0):
        print("opponet win")                  
    elif(compChoice == 0 and playerChoice == 1):
        print("oppponet win")        
    elif(compChoice == 0 and playerChoice == -1):
        print("you win")        
    elif(compChoice == 1 and playerChoice == -1):
        print("opponent win")        
    elif(compChoice == 1 and playerChoice == 0):
        print("you win")        
    else:
        print("something went wrong")       


