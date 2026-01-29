import random

def guess_number(level):
    """Game for guessing a number based on level."""
    if level == 1:
        number = random.randint(1, 10)
        max_attempts = 5
    elif level == 2:
        number = random.randint(1, 50)
        max_attempts = 7
    elif level == 3:
        number = random.randint(1, 100)
        max_attempts = 10
    else:
        print("Invalid level! Defaulting to Level 1.")
        number = random.randint(1, 10)
        max_attempts = 5

    print(f"\nGuess the number! You have {max_attempts} attempts.")

    attempts = 0
    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Invalid input! Enter a number.")
            continue  

        attempts += 1

        if guess == number:
            print(f"Correct! You guessed in {attempts} attempts.")
            return max_attempts - attempts + 1  
        elif guess < number:
            print("Too low!")
        else:
            print("Too high!")

    print(f"Out of attempts! The number was {number}.")
    return 0  


def main():
    print("=== Welcome to the Number Guessing Game ===")
    print("Levels: \n1 - Easy (1 to 10)\n2 - Medium (1 to 50)\n3 - Hard (1 to 100)")

    total_score = 0

    for round_num in range(1, 4): 
        try:
            level = int(input(f"\nRound {round_num}: Choose a level (1-3): "))
        except ValueError:
            level = 1

        score = guess_number(level)
        total_score += score
        print(f"Round {round_num} Score: {score}")
        print("-" * 30)
    print(f"\n Final Score after 3 rounds: {total_score}")
main()
