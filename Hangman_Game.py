import random
WORDS = ["python", "developer", "software", "algorithm", "variable", "computer"]
HANGMAN = [
    """
     -----
     |   |
         |
         |
         |
    ========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    ========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    ========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
    ========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    ========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    ========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    ========
    """
]
def hangman_game():
    word = random.choice(WORDS).upper()
    guessed = set()
    wrong = 0
    max_attempts = 6
    print("Welcome to Hangman!")
    while wrong < max_attempts:
        print(HANGMAN[wrong])
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "
        print("Word:", display)
        print("Guessed:", " ".join(sorted(guessed)))
        if "_" not in display:
            print("🎉 You won!")
            print("Word:", word)
            return
        guess = input("Enter a letter: ").upper()
        if len(guess) != 1 or not guess.isalpha():
            print("Enter only one letter!")
            continue
        if guess in guessed:
            print("Already guessed!")
            continue
        guessed.add(guess)
        if guess in word:
            print("Correct!")
        else:
            print("Wrong!")
            wrong += 1
    print(HANGMAN[wrong])
    print("💀 Game Over!")
    print("The word was:", word)
hangman_game()