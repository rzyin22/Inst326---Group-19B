from abc import ABC, abstractmethod
import random

class Player:
    """

    """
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
        """adds new points to score
        Args: points (int)

        Author: Rosie Yin
        """
        if points > 0:
            self.score += points

    def get_move(self,move):
        """ returns respective move instance based on input
        Args: string, exactly "rock" "paper" or "scissors"

        return: corresponding rock() paper() or scissors() class instance

        Author: Rosie Yin
        """
        if move.lower() == "rock":
            return self.rock
        elif move.lower()== "paper":
            return self.paper
        else:
            return self.scissors

    def get_luck(self):
        """returns player luck"""
        return self.luck_modifier
class Move(ABC):
    """ Abstract class for methods associated with rock-paper-scissors moves
        Author: Rosie Yin
    """
    @abstractmethod
    def __init__(self, power_up=None, stage=1):
        """creates new move with a powerup and stage
        Args: power_up (Powerup), stage (int, 1-3)
        Author: Rosie Yin,
        TECHNIQUE CLAIMED: optional parameters
        """
        self.base_points = 5 + stage*5
        self.stage = stage # max 3 stages
        self.power_up = power_up

    def get_points(self, player):
        """ returns the points calculated from player luck and base move points
        Args: player (Player)
        Author: Rosie Yin
        """
        return self.base_points + int(random.random() * player.get_luck())

    def set_stage(self):
        """increments move stage and base points if possible
        Author: Rosie Yin
        """
        if self.stage >= 3:
            raise ValueError("Already at max stage")
        else:
            self.stage += 1
            self.base_points += 5

    def remove_PU(self):
        """ removes the powerup from a move
        Author: Rosie Yin
        """
        self.power_up = None

    def get_power_up(self):
        """returns the current powerup, or none on the move has
        Author: Rosie Yin"""
        return self.power_up

    def __str__(self):
        """returns the move as a string based on current stage and powerups
        Author: Rosie Yin"""
        pass

class Rock(Move):
    def __init__(self, power_up=None, stage=1):
        """creates new rock with a powerup and stage
        Args: power_up (Powerup), stage (int, 1-3)
        Author: Rosie Yin
        TECHNIQUE CLAIMED: super()
        """
        super().__init__(power_up, stage)
        self.eligible_powerups = ["Thorny","Heavy","Shiny"]

    def set_power_up(self, new_power):
        """checks if a powerup can be added to move
        Args: new_power (powerup)
        Author: Rosie Yin
        """
        if self.power_up:
            print("Cannot add additional powerups to this move")
        elif new_power in self.eligible_powerups:
            self.power_up = new_power

    def __str__(self):
        """returns the move as a string based on current stage and powerups
        Author: Rosie Yin"""
        if self.power_up:
            return f"Rock, stage: {self.stage}, power up: {self.power_up}"
        else:
            return f"Rock, stage: {self.stage}"

class Paper(Move): #same as rock class, but different eligible powerups ig
    def __init__(self, power_up=None, stage=1):
        """creates new paper with a powerup and stage
        Args: power_up (Powerup), stage (int, 1-3)
        Author: Rosie Yin
        """
        super().__init__(power_up)
        self.eligible_powerups = ["Thorny", "Carbon Fiber", "Shiny"]

    def set_power_up(self, new_power):
        """checks if a powerup can be added to move
        Args: new_power (powerup)
        Author: Rosie Yin
        """
        if self.power_up:
            print("Cannot add additional powerups to this move")
        elif new_power in self.eligible_powerups:
            self.power_up = new_power

    def __str__(self):
        """returns the move as a string based on current stage and powerups
        Author: Rosie Yin"""
        if self.power_up:
            return f"Paper, stage: {self.stage}, power up: {self.power_up}"
        else:
            return f"Paper, stage: {self.stage}"

class Scissors(Move):
    def __init__(self, power_up=None, stage=1):
        """creates new move with a powerup and stage
        Args: power_up (Powerup), stage (int, 1-3)
        Author: Rosie Yin
        """
        super().__init__(power_up)
        self.eligible_powerups = ["Thorny", "Karambit", "Shiny"]

    def set_power_up(self, new_power):
        """checks if a powerup can be added to move
        Args: new_power (powerup)
        Author: Rosie Yin
        """
        if self.power_up:
            print("Cannot add additional powerups to this move")
        elif new_power in self.eligible_powerups:
            self.power_up = new_power

    def __str__(self):
        """returns the move as a string based on current stage and powerups
        Author: Rosie Yin"""

        if self.power_up:
            return f"Scissors, stage: {self.stage}, power up: {self.power_up}"
        else:
            return f"Scissors, stage: {self.stage}"

class Powerup:
    pass

    descriptions = {"Thorny":"Double the points when winning, double the health lost when losing",
                    "Heavy":"Beats Paper. Once.",
                    "Shiny":"Double money after battle if win",
                    "Carbon Fiber":"Reduces health lost on loss",
                    "Karambit":"Wins if you tie"}
