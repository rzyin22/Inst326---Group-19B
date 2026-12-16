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

class Opponent(Player.Player):
    def __init__(self, difficulty):
        """Create an instance of a new bot opponent with moves
        Author: Kamran Irannejad
        
        Args:
            difficulty(str): opponent tiers (rookie, wizard, champion)
            
        Raises:
            ValueError: If difficulty is not one of the valid tier names
        """
        super().__init__(difficulty)
        self.difficulty = difficulty
        self.name = difficulty
        self.moveset = []
        self.rock = None
        self.paper = None
        self.scissors = None
        
        if difficulty == "Rookie":
            self.health = 50
            self.luck_modifier = 1.0
        elif difficulty == "Wizard":
            self.health = 75
            self.luck_modifier = 1.1
        elif difficulty == "Champion":
            self.health = 100
            self.luck_modifier = 1.25
        else:
            raise ValueError(f"Unknown difficulty: {difficulty}")
        self.create_moveset(difficulty)

    def choose_move(self, player, player_move):
        """Select a move for the opponent, weighted by the players luck modifier.
        Author: Kamran Irannejad
        Args:
            player (Player.Player): the human player
            player_move (Player.Move): the move object chosen by the player

        Returns:
            Player.Move: The opponent's chosen object, either rock, paper, or scissors.
        """
        if player.luck_modifier == 1:
            return self.moveset[random.randint(0, 2)]
            
        outcomes = {
            "rock": (self.scissors, self.rock, self.paper),
            "paper": (self.rock, self.paper, self.scissors),
            "scissors": (self.paper, self.scissors, self.rock),
        }
        p_name = type(player_move).__name__.lower()
        lose_move, tie_move, win_move = outcomes[p_name]

        weights = [max(0.1, player.luck_modifier), 1.0, 1.0] #higher player luck makes the bot more likely to lose or tie
        return random.choices([lose_move, tie_move, win_move], weights=weights, k=1)[0]

    def create_moveset(self, difficulty):
        """populate self.rock, self.paper, self.scissors, and self.moveset
        
        Author: Kamran Irannejad
        
        Args:
            difficulty(str): Opponent tier used to scale move stages and powerups
        """
        self.rock = self.make_rock(difficulty)
        self.paper = self.make_paper(difficulty)
        self.scissors = self.make_scissors(difficulty)
        self.moveset = [self.rock, self.paper, self.scissors]

    def make_rock(self, difficulty):
        """Rock move scaled to opponent difficulty

        Author: Kamran Irannejad
        
        Args:
            difficulty(str): Opponent tier (rookie, wizard, or champion)

        Returns:
            Player.Rock: A rock instance with the proper stage and powerup
        """
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Heavy", "Shiny", None, None, None] #50 percent chance of no powerup
            return Player.Rock(power_up_pool[random.randint(0,5)], random.randint(1,2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Heavy", "Shiny"]
            return Player.Rock(power_up_pool[random.randint(0,2)], random.randint(2,3))
        else:
            return Player.Rock()

    def make_paper(self, difficulty):
        """Paper move scaled to opponent difficulty

        Author: Kamran Irannejad
        
        Args:
            difficulty(str): Opponent tier (rookie, wizard, or champion)

        Returns:
            Player.Paper: A paper instance with the proper stage and powerup
        """
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Carbon Fiber", "Shiny", None, None, None] #50% chance of no powerup
            return Player.Paper(power_up_pool[random.randint(0, 5)], random.randint(1, 2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Carbon Fiber", "Shiny"]
            return Player.Paper(power_up_pool[random.randint(0, 2)], random.randint(2, 3))
        else:
            return Player.Paper()

    def make_scissors(self, difficulty):
        """Scissors move scaled to opponent difficulty

        Author: Kamran Irannejad
        
        Args:
            difficulty(str): Opponent tier (rookie, wizard, or champion)

        Returns:
            Player.Scissors: A scissors instance with the proper stage and powerup
        """
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Karambit", "Shiny", None, None, None] #50% chance of no powerup
            return Player.Scissors(power_up_pool[random.randint(0, 5)], random.randint(1, 2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Karambit", "Shiny"]
            return Player.Scissors(power_up_pool[random.randint(0, 2)], random.randint(2,3))
        else:
            return Player.Scissors()

