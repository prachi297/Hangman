# ─────────────────────────────────────────────
#  Task 1: Hangman Game
#  Concepts: random, while loop, if-else, strings, lists
# ─────────────────────────────────────────────

import random

# ── Predefined word list ──────────────────────
WORDS = ["python", "hangman", "keyboard", "program", "variable"]
MAX_WRONG = 6

# ── ASCII art stages (0 wrong → 6 wrong) ──────
HANGMAN_ART = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    ========="""
]


def display_state(word, guessed, wrong_count, wrong_letters):
    """Print the gallows, masked word, and wrong letters."""
    print(HANGMAN_ART[wrong_count])
    print()

    # Show guessed letters; hide the rest with underscore
    display_word = " ".join(ch if ch in guessed else "_" for ch in word)
    print("  Word:", display_word)

    remaining = MAX_WRONG - wrong_count
    print(f"  Wrong guesses ({wrong_count}/{MAX_WRONG}):", " ".join(wrong_letters) or "none")
    print(f"  Guesses remaining: {remaining}")
    print()


def get_guess(guessed_letters):
    """Prompt the player for a single new letter."""
    while True:
        guess = input("  Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("  Enter a single letter.")
        elif guess in guessed_letters:
            print(f"  You already guessed '{guess}'. Try another.")
        else:
            return guess


def play():
    word = random.choice(WORDS)
    guessed = set()        # all letters guessed so far
    wrong_letters = []     # only the incorrect ones
    wrong_count = 0

    print("\n" + "=" * 40)
    print("         Welcome to Hangman!")
    print("=" * 40)

    while True:
        display_state(word, guessed, wrong_count, wrong_letters)

        # ── Win check ──────────────────────────
        if all(ch in guessed for ch in word):
            print(f"  You won! The word was: {word.upper()}")
            break

        # ── Lose check ─────────────────────────
        if wrong_count >= MAX_WRONG:
            print(f"  Game over! The word was: {word.upper()}")
            break

        # ── Get and process guess ──────────────
        guess = get_guess(guessed)
        guessed.add(guess)

        if guess in word:
            print(f"  '{guess}' is in the word!")
        else:
            wrong_count += 1
            wrong_letters.append(guess.upper())
            print(f"  '{guess}' is not in the word.")


def main():
    while True:
        play()
        again = input("\n  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("  Thanks for playing!")
            break


if __name__ == "__main__":
    main()