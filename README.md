## 🎲 Dice Rolling Game (Python)

A simple interactive dice game for 2–4 players, built in Python.
Each player takes turns rolling a die to accumulate points. The first player to reach 50 points wins the game!
 
 
## 📌 Features

- Supports 2 to 4 players

- Random dice rolls using Python's random module

- Turn-based gameplay

- Risk-based mechanic:

    - Rolling a 1 ends your turn and resets your points for that turn

    - Rolling 2–6 adds points to your turn total

- Automatically determines the winner


## 🎮 How the Game Works

1. The game asks for the number of players (2 to 4).

2. Each player begins with 0 points.

3. On a player’s turn:

  - hey choose whether to roll the die.
  - If they roll:

      - Rolling 1 ends their turn and they score 0 for that round.

      - Rolling 2–6 adds to their turn score.

   - The player can continue rolling or stop at any time.
4. When done, their turn score is added to their total score.

6. The first player to reach 50 points wins.

## ▶️ How to Run the Game

### 1. ake sure Python 3 is installed.

### 2. Save the game code to a file, for example:
```python
dice_game.py
```

### 3.Run it using:
```python
python dice_game.py

```
## 🧠 Game Logic Overview
### Dice Roll
A simple function returns a random number between 1 and 6:
```python
def roll():
    return random.randint(1, 6)
```

### Player Turns

- Each player gets one turn per round.

- The player's turn score resets if a 1 is rolled.

- Otherwise, rolled values are added until the player decides to stop.

### Game End

The game finishes when any player reaches or exceeds 50 points.

## 📊 Example Gameplay

```pgsql
Enter the number of players: 3
Player 1 turn has just started!

Your total score is 0
Would you like to roll the game? (y/n): y
You rolled a 5
Your Current Score: 5
Would you like to roll the game? (y/n): y
You rolled a 1 Turn done!
----------------------------------------------
The player 2 has won!

```

### 📝 Notes

- You can modify max_score to change the winning score.

- Feel free to expand the game with:

    -Player names

    - Score history

    - Improved UI

    - GUI version (Tkinter, PyGame)
