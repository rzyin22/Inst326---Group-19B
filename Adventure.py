import Player
from Bot import Opponent
from Logic import Algorithm
import Shop
"""
Gameplay Loop:

Display player information (health, ect)
Encounter new opponent, choose either rock, paper or scissors, calculate result, modify player
enter shop: choose to either upgrade, or buy powerups (randomly generate 3)


"""


def move_checker(input):
    valid_moves = ["rock","scissors","scissors"]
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

    def start_game(self):
        instructions()
        name = input("Please enter your name")
        self.new_player = Player.Player(name)



    def check_win(self):
        if self.new_player.score() >= 100:
            return True
        return False
    def create_opponent(self):
        pass
