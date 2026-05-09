import random 
ai=random.randint(1,100)
attempts=0
while attempts<=6:
    attempts+=1
    me=int(input("Enter the guess -> "))
    if me<ai:
        print("Its too low ")
    elif me>ai:
        print("Its too high")
    else:
        print("You have guessed it RIGHT ! CONGRATS ")
        break
else:
    print("Better luck next time")