import random

class GuessingGame:

    def __init__(self):
        self.number = random.randint(1, 100)
        self.attempts = 0

    def play(self):
        print("\nGuess the number between 1 and 100")

        while True:
            guess = int(input("Enter your guess: "))
            self.attempts += 1

            if guess > self.number:
                print("Too high!")
            elif guess < self.number:
                print("Too low!")
            else:
                print(f"Correct! You guessed in {self.attempts} attempts.")
                break


while True:
    game = GuessingGame()
    game.play()

    again = input("\nPlay again? (y/n): ").lower()
    if again != 'y':
        print("Game ended.")
        break