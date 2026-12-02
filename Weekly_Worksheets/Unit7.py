# Unit 7 Consolidate - Task 1
# Guess the Number game demonstrating loops.

import random


def play_game():
    """Let the player guess a randomly selected number."""
    secret_number = random.randint(1, 20)
    maximum_attempts = 5

    print("Guess the Number!")
    print("I have selected a number between 1 and 20.")
    print("You have", maximum_attempts, "attempts.")

    for attempt in range(1, maximum_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if guess == secret_number:
            print("Correct! You guessed the number.")
            return
        elif guess < secret_number:
            print("Too low. Try a higher number.")
        else:
            print("Too high. Try a lower number.")

    print("You have used all attempts. The number was", secret_number)


if __name__ == "__main__":
    play_game()
