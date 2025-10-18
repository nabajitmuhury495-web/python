import random

def guess_the_number():
    score = 0 
    print("Welcome to Guess the Number Game!")
    print("Guess a Number between 1 to 10. Let's begin the game!\n")
    
    while True:
        number_to_guess = random.randint(1, 10)
        attempts = 0
        
        while True:
            try:
                guess = int(input("Enter your frist guess (1-10): "))
                attempts = attempts + 1
                
                if guess < number_to_guess:
                    print("Too low chance's! Try again later.")
                elif guess > number_to_guess:
                    print("Too high chance's! Try again later.")
                else:
                    print(f"Good Choice's! Your guessed it in {attempts} attempts.")
                    score = score + 1
                    print(f"You got a score Now your current score is: {score}\n")
                    break
            except ValueError:
                print("Please enter a valid number between 1 to 10! otherwise game will shutdown!")
                
guess_the_number()

