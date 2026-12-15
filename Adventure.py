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

    Author: Rosie Yin
    """
    valid_moves = ["rock","paper","scissors"]
    if move_input.lower() in valid_moves:
        return True
    else:
        print("Invalid input. please enter either rock, paper, or scissors")
        return False

def instructions():
    """prints the game instructions

    Author: Rosie Yin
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

        Author: Rosie Yin
        """
        self.new_player = None
        self.current_op = None #current_opponent
        self.round = 1
        self.game_state = False

    def instance(self):
        """Runs the game loop until a win/loss

        Author: Rosie Yin
        """
        self.start_game() #player creation

        while not self.game_state: #Not won/loss
            self.get_round_info()
            print(self.new_player)
            self.new_match() #starts a new match of rock paper scissors, input loop
            print(self.new_player)
            if not self.check_win() and not self.check_loss():#win con/loss con not active
                Shop.open(self.new_player) # opens shop, input loop
                self.round+=1
                print("---------------------------")
            elif self.check_loss() or self.check_win():
                self.game_state = True
            else:
                continue
        print("game over!")
        if self.check_win():
            print(f"Congratulations {self.new_player.name}! You won ultimate rock paper scissors!")
        else:
            print("better luck next time!")

    def start_game(self):
        """Explain the rules and then create new player object by asking for their name
        Args:
            Asks for player's name as input
        Side effect:
            prints the player's chosen name and current state

        Author: Rosie Yin
        """
        instructions()
        name = input("Please enter your name:\n")
        self.new_player = Player.Player(name)


    def new_match(self):
        """ Creates a new rock-paper-scissors match with an opponent

        Side effect: prints match win/loss

        Author: Rosie Yin
        """
        match_end = False # game is not won yet
        result = None #blank result for state checking

        self.create_opponent()
        print(f"Opponent:{ self.current_op.difficulty}")

        while not match_end:
            move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            while not move_checker(move_input): #repeats until valid input
                move_input = input("Choose Your Action: \nRock, Paper, or Scissors\n")
            move = self.new_player.get_move(move_input) #returns a player's move object based on a matching str #dunder method NOT IMPLEMENTED YET
            op_move = self.current_op.choose_move(self.new_player, move)
            print("---------------------------")
            print(f"Your opponent chose: {op_move}")
            result = Logic.calculate_result(self.new_player, self.current_op, move,op_move)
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
        """
        checks if the win condition (player points is equal or exceeds 100) has been met yet

        Returns: bool
        Author: Rosie Yin
        """
        if self.new_player.score >= 100:
            return True
        return False

    def check_loss(self):
        """
        checks if the loss condition (player health less or equal to 0) has been met yet

        Returns: bool

        Author: Rosie Yin
        """
        if self.new_player.health <=0:
            return True
        return False

    def create_opponent(self):
        """creates a new opponent depending on how many rounds have passed

        replaces self.current_op with the new opponent

        Author: Rosie Yin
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

        Author: Rosie Yin
        """
        print(self.current_op)

    def get_round_info(self):
        """formats the current round number and prints
        side effect: prints as str

        Author: Rosie Yin
        """
        print(f"Round: {self.round}")

if __name__ == "__main__":
    #testing goes here
    demo = NewGame()
    assert demo.round == 1
    demo.instance()
