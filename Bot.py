import Player

"""
Is a simplified player class with random generation code to determine moves and their upgrades
Opponent.act(self, Player) determines what move they make, affected by the player’s and bot’s own luck stat Returns “rock”, “paper”, or “scissors”. Harder opponents also look at the Player’s recent movers and counter based on the Player’s behavior.
name(str)
Health (int)
Luck modifier(float)
generate_upgrades(level): Gives opponent random/pseudorandom powerups from the game data

"""

class Opponent(Player):
    def __init__(self):
        """Create an instance of a new bot opponent with moves

        """
        pass
