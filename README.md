# Inst326---Group-19B
Ultimate rock paper scissors<br>


**Files:**<br>
**Adventure.py:**<br>
* The main game loop code where inputs are handled
* Win, loss, and player status are checked here 

**Player.py:**<br>
*   Contains the player and move classes

**Logic.py**<br>
*   Match result Algorithm
* Calculates health loss and match state

**Shop.py<br>**
* creates a new shop after match, improves moves

**Bot.py**<br>
* Defines opponent tiers with scaled moves and powerups
* Includes  luck-weighted random move selection

**How to Run:**
(requires python downloaded)<br>
after downloading the files, open the terminal and navigate to the file path
(example, 
> cd filepath/Inst326---Group-19B 
>
and then run 
>py adventure.py
>
(try replacing py with python or python3 depending on your installation)

**Testing:**<br>
Tests for Logic.py are in test_logic.py and use pytest. In the terminal, navigate to the file path and run
>py -m pytest
>
(try replacing py with python or python3 depending on version)

**test_logic.py**<br>
* Match tie: rock vs rock returns "Tie"
* Match win: rock vs scissors returns "Win"
* Match loss: rock vs paper returns "Loss"
* Powerup: a Heavy rock beats paper, then the powerup is used up
* Winning: a win adds points to the score and $20 to money
* Losing: a loss takes 10 health and the score stays the same

**Instructions:**<br>
Welcome to Ultimate Rock Paper Scissors
Your goal is to win enough rock-paper-scissors matches to reach a score of 100!
After every match, you gain money and have an option to upgrade your moves to score more points, 
or buy powerups for them to tip the balance in your favor...but your opponents also get powerups too


[contributions.csv](contributions.csv)
