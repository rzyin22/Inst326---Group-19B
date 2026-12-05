import Player
from Bot import Opponent
#from Logic import Algorithm
import Shop
"""
Gameplay Loop:

Display player information (health, ect)
Encounter new opponent, choose either rock, paper or scissors, calculate result, modify player
enter shop: choose to either upgrade, or buy powerups (randomly generate 3)


"""

def move_checker(input):
    valid_moves = ["rock","paper","scissors"]
    if input.lower() in valid_moves:
        return True
    else:
        print("please enter either rock, paper, or scissors")
        return False

def instructions():
    print("""Welcome to Ultimate Rock Paper Scissors /n



    """)
class NewGame:
    def __init__(self):
        self.new_player = None
        self.current_op = None #current_opponent
        self.round = 0

    def start_game(self):
        instructions()
        name = input("Please enter your name")
        self.new_player = Player.Player(name)
        print(self.new_player)



    def check_win(self):
        """"
        checks if the win condition has been met yet
        Returns: bool
        """
        if self.new_player.score() >= 100:
            return True
        return False

    def create_opponent(self):
        """"

        """
        if self.round < 3:
            self.current_op = Opponent("Rookie")
        elif self.round < 6:
            self.current_op = Opponent("Champion")
        else:
            self.current_op = Opponent("Wizard")
