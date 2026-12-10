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
    def __init__(self, name):
        self.name = name
        self.money = 35
        self.health = 75
        self.score = 0
        self.powerups = []
        self.luck_modifier = 1.0
        self.rock = Rock()
        self.paper = Paper()
        self.scissors = Scissors()
        
    def spend_money(self, amount):
        if self.money < amount:
            raise ValueError("You do not have enough money.")
        self.money -= amount

    def earn_money(self, amount):
        if amount > 0:
            self.money += amount
    
    def __str__(self):
        return f"Health: {self.health} | Money: {self.money} | Score: {self.score}"

    def add_score(self, points):
        if points > 0:
            self.score += points

    def get_move(self,move):
        if move.lower() == "rock":
            return self.rock
        elif move.lower()== "paper":
            return self.paper
        else:
            return self.scissors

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
    @abstractmethod
    def __init__(self, power_up=None, stage=1):
        self.base_points = 5 + stage*5
        self.stage = stage # max 3 stages
        self.__power_up = power_up

    def get_points(self, player):
        return self.base_points + int(random.random() * player.get_luck())

    def set_stage(self):
        if self.stage >= 3:
            raise ValueError("Already at max stage")
        else:
            self.stage += 1
            self.base_points += 5

    def remove_PU(self):
        self.__power_up = None

    def __str__(self):
        pass

class Rock(Move):
    def __init__(self, power_up=None, stage=1):
        super().__init__(power_up, stage)
        self.eligible_powerups = ["Thorny","Heavy","Shiny"]

    def set_power_up(self, new_power):
        """

        """
        if self.__power_up:
            print("Cannot add additional powerups to this move")
        elif new_power in self.eligible_powerups:
            self.__power_up = new_power

    def get_power_up(self):
        return None

    def __str__(self):
        if self.__power_up:
            return f"Rock, stage: {self.stage}, power up: {self.__power_up}"
        else:
            return f"Rock, stage: {self.stage}"

class Paper(Move): #same as rock class, but different eligible powerups ig
    def __init__(self, power_up=None, stage=1):
        super().__init__(power_up)
        self.eligible_powerups = ["Thorny", "Laminated", ""]
    def __str__(self):
        if self.__power_up:
            return f"Paper, stage: {self.stage}, power up: {self.__power_up}"
        else:
            return f"Paper, stage: {self.stage}"

class Scissors(Move):
    def __init__(self, power_up=None, stage=1):
        super().__init__(power_up)
        self.eligible_powerups = ["Thorny", "", ""]

    def __str__(self):
        if self.__power_up:
            return f"Scissors, stage: {self.stage}, power up: {self.__power_up}"
        else:
            return f"Scissors, stage: {self.stage}"

class Powerup:
    pass

    descriptions = {"Thorny":"Double the points when winning, double the health lost when losing",
                    "Heavy":"Beats Paper. Once.",
                    "Shiny":"Double money after battle if win",
                    "Carbon Fiber":"Reduces health lost on loss",
                    "Karambit":"Wins if you tie"}
