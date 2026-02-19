import random

def guessing_game():
    number = random.randint(1,100)
    attempts = 0

    print("=== Please Guess the Number from 1 to 100 ===")

    while True:
        guess = int(input("Enter your guess: "))
        attempts +=1

        if guess < number:
            print("Too low ! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"Correct! You got it in {attempts} attempts! Congratulations")
            break

guessing_game()