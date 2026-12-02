"""
TODO:

Player class -> contains stat information and resources
Variables
Money (int)
Health (int)
Score (int)
Powerups (list)
Luck modifier (float)
Has rock, paper, scissors classes
Functions (non-exhaustive)
upgrade_move(self, move): Checks that the player can afford the move. Deducts cost and upgrades it. Throws an error if the move is already level 3 or the player cannot afford it.
use_powerup(self, powerup, move): Takes an item from a player's list of powerups and adds it to move using add_PU. Throws an error if the move cannot take this powerup.
spend_money(self, amount) / earn_money(self, amount): Changes player’s money. If the player does not have enough money to spend, throws ValueError.
__str__(self): Returns a string containing the players stats
“Health: 70 | Money: $35 | Score: 45”

"""
from abc import ABC, abstractmethod
import random

class Player:
    def __init__(self):
        self.money = 35
        self.health = 75
        self.score = 0
        self.powerups = []
        self.luck_modifier = 1.0???
        self.rock = Rock()
        self.paper = Paper()
        self.scissors = Scissors()
#Method to sepnd money    
    def spend_money(self, amount):
        if self.money < amount:
            raise ValueError("You do not have enough money.")
        self.money -= amount
#Method to be earn money
    def earn_money(self, amount):
        
        self.money += amount
    
    def __str__(self):
        return f"Health: {self.health} | Money: {self.money} | Score: {self.score}"
"""
TODO:
Variables
Name (str)
Stage (int 1-3)
Base points (int)
Functions
upgrade(): Increments the current stage and increases the base score. If stage is 3, will raise an error.
calculate_points(luck_modifier): Calculates score. Multiplies base score by any powerups in this move (e.g. thorny) and has a chance to gain additional points depending on the luck modifier.
add_PU(Powerup): Adds the specified powerup if it is in Valid_moves for this move and does not exceed a total weight of 5. Otherwise, it raises an error.
remove_PU(self): Removes used powerups (e.g laminated when used once).

"""
class Move(ABC):
    def __init__(self):
        self.name = ""
        self.stage = 1
        self.base_points = 10
#Goes up one stage and adds to the base score. Gives an error if it's already at stage 3.
    def upgrade(self)
        if self.stage >= 3:
            raise ValueError("Already at max stage")
        self.stage += 1
        self.base_points += 5

        

class Rock(Move):
    pass

class Paper(Move):
    pass

class Scissors(Move):
    pass
