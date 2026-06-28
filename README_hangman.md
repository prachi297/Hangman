# Hangman Game

A classic text-based Hangman game built in Python using `random`, `while` loops, `if-else`, strings, and lists — no external libraries required.

## Demo

```
       -----
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========

  Word: p _ t h _ n
  Wrong guesses (4/6): E A I U
  Guesses remaining: 2

  Guess a letter: o
  'o' is in the word!

  Word: p _ t h o n
  Guess a letter: y
  You won! The word was: PYTHON
```

## Features

- 5 predefined words: `python`, `hangman`, `keyboard`, `program`, `variable`
- 6 incorrect guesses allowed before game over
- ASCII art gallows that builds step by step
- Tracks and displays wrong letters
- Play again prompt after each round

## Getting Started

**Requirements:** Python 3.x (no extra packages needed)

```bash
# Clone the repo
git clone https://github.com/your-username/hangman.git
cd hangman

# Run the game
python hangman.py
```

## Project Structure

```
hangman/
│
├── hangman.py   # Main game script
└── README.md    # Project documentation
```

## How It Works

```
Start
  │
  ▼
Pick random word
  │
  ▼
Show masked word + gallows
  │
  ▼
Get letter guess ──► Already guessed? → Ask again
  │
  ├── Correct → reveal letter → all revealed? → WIN
  │
  └── Wrong   → wrong_count++ → draw next body part
                    │
                    └── wrong_count == 6? → LOSE
```

## Key Concepts Used

| Concept | Usage |
|---|---|
| `random` | `random.choice()` picks a word each game |
| `while` loop | Keeps the game running until win or lose |
| `if-else` | Checks correct/wrong guess, win/lose condition |
| Strings | Masking letters, `.lower()`, `.strip()`, `in word` |
| Lists | Word bank, wrong letters list, ASCII art stages |

## Extending the Game

Add more words to the `WORDS` list in `hangman.py`:

```python
WORDS = ["python", "hangman", "keyboard", "program", "variable",
         "function", "loop", "string", "boolean", "integer"]
```

Or increase difficulty by reducing `MAX_WRONG`:

```python
MAX_WRONG = 4  # Only 4 wrong guesses allowed
```

## License

MIT — free to use and modify.
