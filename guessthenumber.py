import random
from itertools import count

guess = 105

number = random.randint(0,100)

count = 0
win = 0
lives = 8

while guess != number and lives> 0:
    guess = int(input("A NUMBER BETWEEN 0 AND 100: "))
    count += 1
    if guess == number:
        print("RIGHT!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        win = 1
    elif guess > number:
        print("DOWN")
        lives = lives - 1
    else:
        print("UP")
        lives = lives -1

    print("LIVES: ",lives)

if win == 1:
    print("WIN",count,"GUESSES")
else:
    print("GAME OVER")
    print("NUMBER WAS: ",number)