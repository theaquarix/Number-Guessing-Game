import random

print("**Number Guessing Game**")

while True:
    try:
        min_num = int(input("Enter the minimum number: "))
        max_num = int(input("Enter the maximum number: "))

        if min_num >= max_num:
            print("Minimum number must be smaller than maximum number.")
            continue

        break

    except ValueError:
        print("Please enter valid numbers.")

secret_number = random.randint(min_num, max_num)

while True:
    try:
        guess = int(input(f"Guess ({min_num}-{max_num}): "))

        if guess < min_num or guess > max_num:
            print(f"Please guess between {min_num} and {max_num}.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess < secret_number:
        print("Too low")

    elif guess > secret_number:
        print("Too high")

    else:
        print("Bal khelmu you won congrats")
        break
