import random

while True:
    print("\n WELCOME TO NUMBER GUESSING GAME ")
    print("1. Easy (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard (1 - 200)")

    try:
        choice = int(input("Choose difficulty level (1-3): "))

        if choice == 1:
            max_num = 50
            max_attempts = 10
            print("You selected Easy Level.")
        elif choice == 2:
            max_num = 100
            max_attempts = 5
            print("You selected Medium Level.")
        elif choice == 3:
            max_num = 200
            max_attempts = 3
            print("You selected Hard Level.")
        else:
            print("Invalid choice! Please choose between 1 and 3.")
            continue

        num = random.randint(1, max_num)
        count = 0

        while count < max_attempts:
            try:
                guess = int(input(f"\nGuess a number between 1 and {max_num}: "))

                if guess < 1 or guess > max_num:
                    print(f"Please enter a number between 1 and {max_num}.")
                    continue

                count += 1

                if num == guess:
                    print(f"Congratulations! You guessed the correct number in {count} attempts.")
                    break
                elif num > guess:
                    print("You have to guess higher.")
                else:
                    print("You have to guess lower.")

                print(f"Attempts remaining: {max_attempts - count}")

            except ValueError:
                print("Invalid input! Please enter a valid number.")

        if count == max_attempts and guess != num:
            print(f"\nSorry! You have used all {max_attempts} attempts.")
            print(f"The correct number was {num}.")

        play_again = input("\nDo you want to play again? (yes/no): ").lower()

        if play_again != "yes":
            print("\nThank you for playing! Goodbye.")
            break

    except ValueError:
        print("Invalid choice! Please enter a number between 1 and 3.")
