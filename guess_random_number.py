
import random

num = random.randint(1, 100)
count = 0

while count < 5:
    try:
        guess = int(input("Enter a number between 1 and 100: "))
        count += 1

        if num == guess:
            print(f"You guessed the right number in {count} tries!")
            break
        elif num > guess:
            print("You have to guess higher.")
        else:
            print("You have to guess lower.")

        print(f"Attempts remaining: {5 - count}")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

if count == 5 and guess != num:
    print(f"Sorry! You have used all 5 attempts.")
    print(f"The correct number was {num}.")
