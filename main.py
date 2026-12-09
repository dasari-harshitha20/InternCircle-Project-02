

import random


# Number Guessing Game
def number_guessing_game():

    best_score = 0

    while True:

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100.")
        print("You have 5 attempts.")

        secret_number = random.randint(1, 100)
        attempts = 0
        score = 100
        max_attempts = 5

        while attempts < max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Enter a number between 1 and 100.")
                    continue

                attempts += 1

                if guess < secret_number:
                    print("Too Low!")
                    score = max(0, score - 10)

                elif guess > secret_number:
                    print("Too High!")
                    score = max(0, score - 10)

                else:
                    print("\nCongratulations! Correct Guess!")
                    break

            except ValueError:
                print("Invalid input! Enter a whole number.")

        if attempts == max_attempts and guess != secret_number:
            print("\nYou have used all your attempts.")
            print("The correct number was:", secret_number)
            score = 0

        print("\nTotal Attempts:", attempts)
        print("Your Score:", score)

        if score > best_score:
            best_score = score

        print("Best Score:", best_score)

        play_again = input("\nPlay again? (yes/no): ").lower()

        if play_again != "yes":
            break


# Main Menu
def main():

    while True:

        print("\n===================================")
        print(" NUMBER GUESSING GAME & WORD COUNTER")
        print("===================================")

        print("1. Play the Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            from word_counter import word_counter
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")


# Program Execution
if __name__ == "__main__":
    main()
