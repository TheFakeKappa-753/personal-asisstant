import random

random_number = random.randint(1, 100)
guessing_number = int(input("Guess a number the number : "))
guess_count = 0

while guessing_number != random_number:
    guess_count += 1
    if guessing_number < random_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guessing_number = int(input("Guess a number the number : "))

print(f"Congratulations! You guessed the number in {guess_count} attempts.")