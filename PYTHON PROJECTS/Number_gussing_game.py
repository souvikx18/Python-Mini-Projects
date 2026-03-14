import random

a=random.randint(1,1000)

while True:
    userchoice= input("Guess the number or QUIT(Q): ")
    if(userchoice=="Q"):
        break

    userchoice=int(userchoice)

    if(userchoice==a):
        print("Correct guess..!!")
        break
    elif(userchoice<a):
        print("Your number has too small. Take a bigger guess...")
    else:
        print("Your number has too big. Take a smaller guess...")

print("----------GAME OVER-------------")