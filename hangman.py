import random

# Step 1: Create a list of five words
words = ["apple", "mango", "python", "tiger", "flower"]

# Step 2: Select a random word
secret_word = random.choice(words)

# Step 3: Create an empty list
guessed_letters = []

# Step 4: Set the wrong guess limit
wrong_guesses = 0
max_guesses = 6

print("Welcome to the Hangman Game!")
print("Guess the word one letter at a time.")

# Step 5: Start the game
while wrong_guesses < max_guesses:

    # Display the hidden word
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong guesses:", wrong_guesses, "/", max_guesses)

    # Check whether the player has won
    if "_" not in display:
        print("Congratulations! You won!")
        break

    # Take a letter from the player
    guess = input("Guess a letter: ").lower()

    # Validate the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Step 6: Display the final result
if wrong_guesses == max_guesses:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
