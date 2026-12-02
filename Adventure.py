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
class NewGame:
    def start_game(self):
        self.instructions()
        name = input("Please enter your name")
        new_player = Player(name)


    def instructions(self):
        print("""Welcome to Ultimate Rock Paper Scissors /n
        
        
        
        """)
    def check_win(self):
        pass
    def create_opponent(self):
        pass

    def move_checker(self, input):
        valid_moves = ["rock","scissors","scissors"]
        if input in valid_moves:
            return True
        else:
            print("please enter either rock, paper, or scissors")
            return False
