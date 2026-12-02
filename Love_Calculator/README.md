# Love Calculator

A fun Python program that gives two names a love score. It looks for the letters of the words **TRUE** and **LOVE** in the names, then puts the two counts side by side to make the score.

I wrote it two ways to practice different Python skills.

| File | Style | What I practiced |
|---|---|---|
| [love_calculator1.py](love_calculator1.py) | Step by step | `for` loops, `if letter in`, building a string |
| [love_calculator.py](love_calculator.py) | Function | `def`, parameters, `.count()` |

## Version 1: love_calculator1.py (for loops)

- You type the boyfriend's name, then the girlfriend's name.
- The program checks the first name for each letter in TRUE. Each letter it finds adds 1 point.
- It checks the second name for each letter in LOVE. Each letter it finds adds 1 point.
- The two points sit side by side to make the score. 2 and 2 make 22.
- Each letter counts only once, so the top score is 44.

**Example:** Romeo has R and E from TRUE = 2. Juliet has L and E from LOVE = 2. Score: **22**.

## Version 2: love_calculator.py (function)

- You type two names.
- The function `calculate_love_score()` joins both names and turns them into capital letters.
- It counts every T, R, U and E in the joined names. That is the first number.
- It counts every L, O, V and E. That is the second number.
- The two numbers sit side by side to make the score.
- A letter counts every time it shows up, and E is in both words, so the score can go above 44.

**Example:** Romeo + Juliet has T, R, U, E, E from TRUE = 5, and L, O, O, E, E from LOVE = 5. Score: **55**.

## Same names, different scores

The two versions follow different rules, so the same names can get different scores. Romeo + Juliet gets 22 in Version 1 and 55 in Version 2.

## How to run

```
python love_calculator1.py
python love_calculator.py
```

Type the two names when the program asks.
