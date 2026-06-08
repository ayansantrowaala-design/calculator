from random import randint
print("you are playing a no guessing game")
number=randint(1,100)
while True:
    guess=int(input("Enter a no between 1 to 100: "))
    if(number>guess):
        print("Enter a bigger no")
        continue
    elif(number<guess):
        print("Enter a smaller no")
        continue 
    else:
        print("you guessed it right")
    break           
