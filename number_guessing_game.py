import random
from hangman_art import logo6
random_number= random.randint(1,100)

game_over=False
print(logo6)
print("Welcome to number guessing game\nI will choose a random number between 1 and 100 and you have to guess it.")
level=input("Select level of game-'easy' or 'hard'\n")
if level=="easy":
    lives=10
else:
    lives=5

while game_over==False:    
    guess=int(input(f"Make a guess:                               lives={lives}\n"))
    if guess>random_number:
        print("Number is too high")
        lives-=1
    elif guess<random_number:
        print("Number is too low")
        lives-=1
    elif guess==random_number:
        print(f"you guessed it!, You won. Number is {guess}")
        game_over=True

    if lives==0:
        print("You are out of lives, You lose")
        game_over=True
    


