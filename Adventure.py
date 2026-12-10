import Logic
import Player
from Bot import Opponent
import Shop
"""
Gameplay Loop:

Display player information (health, ect)
Encounter new opponent, choose either rock, paper or scissors, calculate result, modify player
enter shop: choose to either upgrade, or buy powerups (randomly generate 3)


"""

def move_checker(move_input):
    """Checks if the input is either rock, paper, or scissors
    Args:
         move_input (string)
    Returns: Bool
    Side effect: prints a failure case statement
    """
    valid_moves = ["rock","paper","scissors"]
    if move_input.lower() in valid_moves:
        return True
    else:
        print("Invalid input. please enter either rock, paper, or scissors")
        return False

def instructions():
    """prints the game instructions
    """
    print("""
Welcome to Ultimate Rock Paper Scissors
Your goal is to win enough rock-paper-scissors matches to reach a score of 100!
After every match, you gain money and have an option to upgrade your moves to score more points, 
or buy powerups for them to tip the balance in your favor.
    """)
class NewGame:
    """Prepares the game environment for a game of ultimate rock paper scissors
    """
    def __init__(self):
        """ Create an instance of a new game by setting up variables to check game state
        """
        self.new_player = None
        self.current_op = None #current_opponent
        self.round = 1
        self.game_state = False

    def instance(self):
        """Runs the game loop

        """
        self.start_game() #player creation

        #FOR DEMO ONLY
        self.new_player.health = 20

        while not self.game_state:
            self.get_round_info()
            print(self.new_player)
            self.new_match() #starts a new match of rock paper scissors
            print(self.new_player)
            if self.check_win():
                break
            if self.check_loss():
                break
            Shop.open(self.new_player) # not implemented yet
            self.round+=1
        print("game over!")


    def start_game(self):
        """Explain the rules and then create new player object by asking for their name
        Args:
            Asks for player's name as input
        Side effect:
            prints the player's chosen name and current state
        """
        instructions()
        name = input("Please enter your name:\n")
        self.new_player = Player.Player(name)


    def new_match(self):
        """




        """
        match_end = False # game is not won yet
        result = None #blank result for state checking

        self.create_opponent()
        print(f"Opponent:{ self.current_op.difficulty}")

        while not match_end:
            move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            while not move_checker(move_input): #repeats until valid input
                move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            move = self.new_player.get_move(move_input) #returns a player's move object based on a matching str #NOT IMPLEMENTED YET
            op_move = self.current_op.choose_move(self.new_player, move)
            print(f"Your opponent chose: {op_move}")
            result = Logic.calculate_result(self.new_player, self.current_op, move,op_move) #NOT IMPLEMENTED YET, SHOULD RETURN RESULT
            print(result)
            if result != "Tie":#checks for a tie, ends game if none
                if result == "Win":
                    #print("you won")
                    break
                elif result == "Loss":
                    #print("you lost")
                    break
                match_end = True
            else:
                print("Tie! Go again!") #continues loop
                continue



    def check_win(self):
        """"
        checks if the win condition (player points is equal or exceeds 100) has been met yet

        Returns: bool
        """
        if self.new_player.score >= 100:
            self.game_state = True
        self.game_state = False

    def check_loss(self):
        if self.new_player.health <=0:
            self.game_state = True

    def create_opponent(self):
        """creates a new opponent depending on how many rounds have passed

        replaces self.current_op with the new opponent
        """
        if self.round < 3:
            self.current_op = Opponent("Rookie")
        elif self.round <= 6:
            self.current_op = Opponent("Champion")
        else:
            self.current_op = Opponent("Wizard")

    def get_op_info(self):
        """ Get opponent information for user
        side effect: prints the current opponent's information as a str
        """
        print(self.current_op)

    def get_round_info(self):
        """formats the current round number and prints
        side effect: prints as str
        """
        print(f"Round: {self.round}")

if __name__ == "__main__":
    #testing goes here
    demo = NewGame()
    assert demo.round == 1
    demo.instance()
