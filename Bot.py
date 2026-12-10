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
        """Create an instance of a new bot opponent with moves"""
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
        if player.luck_modifier == 1:
            num = random.randint(0,2)
            move = self.moveset[num]
        else: #more likely to respond a move ending with a tie or win for the player if player luck is higher
            move = None#wip
        return move

    def create_moveset(self, difficulty):
        """


        """
        self.rock = self.make_rock(difficulty)
        self.paper = self.make_paper(difficulty)
        self.scissors = self.make_scissors(difficulty)
        self.moveset = [self.rock, self.paper, self.scissors]

    def make_rock(self, difficulty):
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Heavy", "Shiny", None, None, None] #50 percent chance of no powerup
            return Player.Rock(power_up_pool[random.randint(0,5)], random.randint(1,2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Heavy", "Shiny"]
            return Player.Rock(power_up_pool[random.randint(0,2)], random.randint(2,3))
        else:
            return Player.Rock

    def make_paper(self, difficulty):
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Carbon Fiber", "Shiny", None, None, None] #50% chance of no powerup
            return Player.Paper(power_up_pool[random.randint(0, 5)], random.randint(1, 2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Carbon Fiber", "Shiny"]
            return Player.Paper(power_up_pool[random.randint(0, 2)], random.randint(2, 3))
        else:
            return Player.Paper

    def make_scissors(self, difficulty):
        if difficulty == "Wizard":
            power_up_pool = ["Thorny", "Karambit", "Shiny", None, None, None] #50% chance of no powerup
            return Player.Scissors(power_up_pool[random.randint(0, 5)], random.randint(1, 2))
        elif difficulty == "Champion":
            power_up_pool = ["Thorny", "Karambit", "Shiny"]
            return Player.Scissors(power_up_pool[random.randint(0, 2)], random.randint(2,3))
        else:
            return Player.Scissors









