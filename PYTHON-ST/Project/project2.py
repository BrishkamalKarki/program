# We are going to write a program that generates a random number and asks the user to 
# guess it. 
# If the player’s guess is higher than the actual number, the program displays “Lower 
# number please”. Similarly, if the user’s guess is too low, the program prints “higher 
# number please” When the user guesses the correct number, the program displays the 
# number of guesses the player used to arrive at the number. 


def game(rand_int):
    print()
    
    print("You will get only 10 chances.\n")
    user_int: int=int(input("Guess any number from 1-100:"))
    count: int=0
    while (user_int!=rand_int and count!=11):
        print()
        count+=1
        if (user_int<rand_int):
            user_int=int(input("Guess a little higher number:"))
        elif (user_int>rand_int):
            user_int=int(input("Guess a little lower number:"))
        if (count==10):
            print("\nNo more chances.\n")
    else:
        print()
        print("\nCongratulations! You guessed right.\nYou won!\n")
    

import random
rand_int: int=random.randint(1,100)
print()
game(rand_int)