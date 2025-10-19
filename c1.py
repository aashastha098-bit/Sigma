print("Welcome to the Number Guessing Game!")

# Step 1: list of numbers
numbers = [10, 20, 30, 40, 50]

# Step 2: judge picks a number (you can manually set it)
judge_choice = numbers[2]  # for example, judge chooses 30

print("The judge has chosen a number from this list:", numbers)

# Step 3: user guesses
guess = int(input("Enter your guess: "))

# Step 4: compare and give result
if guess == judge_choice:
    print("Congratulations! You guessed the correct number!")
elif guess > judge_choice:
    print("Too high! Try a smaller number.")
else:
    print("Too low! Try a larger number.")
