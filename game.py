
import random

print("===== NUMBER GUESSING GAME =====")
print("I have selected a number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("Choose a number between 1 and 100.")

        elif guess < secret_number:
            print("Too low! Try a bigger number.")

        elif guess > secret_number:
            print("Too high! Try a smaller number.")

        else:
            print("Congratulations! You guessed it!")
            print("Attempts:", attempts)
            break

    except ValueError:
        print("Please enter a valid number.")
  
