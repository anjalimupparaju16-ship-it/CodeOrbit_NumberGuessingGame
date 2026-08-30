import random

while True:
    number = random.randint(1, 100)
    attempts = 0

    print("\nGuess the number between 1 and 100.")

    while True:
        attempts += 1
        guess = int(input("Guess the number: "))

        if guess == number:
            print("Congratulations! You guessed the number.")
            print("Attempts:", attempts)
            break

        elif guess < number:
            print("Too low!")

        else:
            print("Too high!")

    again = input("Do you want to play again? (yes/no): ")

    if again.lower() != "yes":
        print("Thanks for playing!")
        break