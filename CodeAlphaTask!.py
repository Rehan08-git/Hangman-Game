import random
words = ["apple", "banana", "grape", "mango", "peach"]
word = random.choice(words)

guessed_letters = []

wrong_guesses = 0

max_attempts = 6


print("Welcome to Hangman!")
while wrong_guesses < max_attempts:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
        print("\nWord:", display)
    if "_" not in display:
        print("Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct guess!")
    else:
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong guess! Attempts left:", max_attempts - wrong_guesses)

if wrong_guesses == max_attempts:
    print("\nGame Over! The word was:", word)
