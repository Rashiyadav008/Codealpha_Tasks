import random

# List of predefined words
word_list = ["python", "apple", "house", "music", "tiger"]

# Select a random word
word = random.choice(word_list)

# Create blanks for the word
guessed_word = ["_"] * len(word)

# Variables to track guesses
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Game loop
while incorrect_guesses < max_attempts and "_" in guessed_word:
    print("Word:", " ".join(guessed_word))
    guess = input("Enter a letter: ").lower()

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check if guessed letter is in the word
    if guess in word:
        print("Correct guess!\n")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        incorrect_guesses += 1
        print("Wrong guess!")
        print("Remaining attempts:", max_attempts - incorrect_guesses, "\n")

# Display result
if "_" not in guessed_word:
    print("Congratulations! You guessed the word:", word)
else:
    print("Game Over!")
    print("The correct word was:", word)
