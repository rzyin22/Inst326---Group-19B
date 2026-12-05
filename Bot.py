import random

import Player
import random
"""
Is a simplified player class with random generation code to determine moves and their upgrades
Opponent.act(self, Player) determines what move they make, affected by the player’s and bot’s own luck stat Returns “rock”, “paper”, or “scissors”. Harder opponents also look at the Player’s recent movers and counter based on the Player’s behavior.
name(str)
Health (int)
Luck modifier(float)
generate_upgrades(level): Gives opponent random/pseudorandom powerups from the game data

"""

class Opponent(Player):
    def __init__(self, difficulty):
        """Create an instance of a new bot opponent with moves

        """
        self.moveset = []
        self.rock = None
        self.paper = None
        self.scissors = None
        if difficulty == "Rookie":
            pass
        elif difficulty == "Wizard":
            pass
        elif difficulty == "Champion":
            pass

    def choose_move(self, player, player_move):
        if player.luck_modifier == 1:
            num = random.randint(0,2)
            move = self.moveset[num]
        else: #more likely to respond a move ending with a tie or win for the player if player luck is higher
            move = None#wip
        return move

    def create_moveset(self, difficulty):
        """


        """
        if difficulty == "Rookie": #No powerups
            self.rock = Player.Rock()
            self.paper = Player.Paper()
            self.scissors = Player.Scissors()
        elif difficulty == "Wizard":#some powerups, upgraded
            pass
        elif difficulty == "Champion":#powerups, upgraded
            pass
        self.moveset = [self.rock, self.paper, self.scissors]

    def make_rock(self):
        pass

    def make_paper(self):
        pass
    def make_scissors(self):
        pass