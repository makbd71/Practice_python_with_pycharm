# Hangman

The classic word game in the terminal. The computer picks a secret word, and you guess it one letter at a time before you run out of lives.

## How to play

1. Run the game:

   ```
   python hangman.py
   ```

2. Type one letter and press Enter.
3. A right letter shows up in the word. A wrong letter costs one life, and more of the hangman is drawn.
4. Find every letter to win. Lose all 6 lives and the game shows the word.

## How it works

- The computer picks a random word from a list of 213 words.
- The word starts as underscores, one for each letter: `_ _ _ _ _`
- A `while` loop keeps asking for letters until you win or run out of lives.
- The program remembers your correct letters, so they stay on screen.
- ASCII art shows the hangman at each stage.

## What I learned

- `while` loops and a `game_over` flag
- `for` loops over the letters of a string
- `random.choice()` to pick a word
- Lists to store correct guesses
- Multi-line strings for ASCII art

## Next steps

- Remove the `print(chosen_word)` test line, so the answer is not shown at the start
- Stop taking a life when a wrong letter is guessed twice
- Accept only one letter at a time
