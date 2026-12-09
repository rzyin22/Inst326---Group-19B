import Logic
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
        print("Invalid input. please enter either rock, paper, or scissors")
        return False

def instructions():
    print("""
Welcome to Ultimate Rock Paper Scissors
Your goal is to win enough rock-paper-scissors matches to reach a score of 100!
After every match, you gain money and have an option to upgrade your moves to score more points, 
or buy powerups for them to tip the balance in your favor.
    """)
class NewGame:
    def __init__(self):
        self.new_player = None
        self.current_op = None #current_opponent
        self.round = 1
        self.game_state = False

    def instance(self):
        self.start_game()
        while not self.game_state:
            self.get_round_info()
            print(self.new_player)
            self.new_match()
            self.check_win()
            #Shop.open() # not implemented yet



    def start_game(self):
        instructions()
        name = input("Please enter your name:\n")
        self.new_player = Player.Player(name)
        print(self.new_player.name)
        print(self.new_player)


    def new_match(self):
        match_end = False # game is not won yet
        result = None
        self.create_opponent()
        print(f"Opponent:{ self.current_op.difficulty}")
        while not match_end:
            move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            while not move_checker(move_input): #repeats until valid input
                move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            move = self.new_player.get_move(move_input) #returns a player's move object based on a matching str #NOT IMPLEMENTED YET
            op_move = self.current_op.choose_move(self.new_player, move)
            result = Logic.calculate_result(self.new_player, self.current_op, move,op_move) #NOT IMPLEMENTED YET, SHOULD RETURN RESULT

            if result != "Tie":
                match_end = False
            else:
                print("Tie! Go again!")
        if result == "Win":
            return True
        else:
            return False


    def check_win(self):
        """"
        checks if the win condition has been met yet
        Returns: bool
        """
        if self.new_player.score() >= 100:
            self.game_state = True
        self.game_state = False

    def create_opponent(self):
        """"

        """
        if self.round < 3:
            self.current_op = Opponent("Rookie")
        elif self.round < 6:
            self.current_op = Opponent("Champion")
        else:
            self.current_op = Opponent("Wizard")

    def get_op_info(self):
        print(self.current_op.difficulty)

    def get_round_info(self):
        print(f"Round:{self.round}")

demo = NewGame()
demo.instance()