import random
words = ["apple", "python", "tiger", "school", "computer"]
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6
print("===== WELCOME TO HANGMAN GAME =====")
while wrong_guesses < max_attempts:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    print("Incorrect guesses:", wrong_guesses)
    print("Remaining attempts:", max_attempts - wrong_guesses)
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations! You guessed the word:", word)
        break
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
else:
    print("\nGame Over!")
    print("The correct word was:", word)
print("\nThank you for playing!")