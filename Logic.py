"""Battle logic for Ultimate Rock Paper Scissors (basic version)."""
"""
TODO:
add powerup handling for the rest of the powerups
gain money after combat 

"""

# Which move each move beats.
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

LIFE_LOST = 10   # health lost on a normal loss


def move_name(move):
    """Return "rock", "paper" or "scissors" for a move.

    Works with a string like "Rock", a move class like Rock, or a move
    object like Rock() (it uses the class name, so Rock gives "rock").

    ValueError if move is None (the bot didn't pick a move) or isn't
    rock, paper or scissors.
    
    """
    if move is None:
        raise ValueError("No move was chosen (got None). Check Bot.choose_move.")
    if isinstance(move, str):
        text = move.strip().lower()
    elif isinstance(move, type):
        text = move.__name__.lower()          # a class like Rock, not Rock()
    else:
        text = type(move).__name__.lower()    # an object like Rock()
    for name in BEATS:
        if name in text:      # also matches names like "PlayerRock"
            return name
    raise ValueError(f"Unknown move: {move!r}")


def get_power_up(move):
    """Return the powerup on a move from Player.py, or None.

    Player.py stores it in self.__power_up inside class Move, which Python
    renames to _Move__power_up (name mangling).
    """
    return getattr(move, "_Move__power_up", getattr(move, "_power_up", None))


def decide_winner(player_move, opponent_move):
    """Return "win", "loss" or "tie" for the player, using normal rules."""
    mine = move_name(player_move)
    theirs = move_name(opponent_move)
    if mine == theirs:
        return "tie"
    if BEATS[mine] == theirs:
        return "win"
    return "loss"


def resolve_battle(player, player_move, opponent_move):
    """Decide one round and return (result, life_lost, points).

    Thorny doubles the points for a win and the life lost for a loss.
    Example: Thorny rock (10 points) vs scissors -> ("win", 0, 20).
    """
    result = decide_winner(player_move, opponent_move)
    multiplier = 2 if get_power_up(player_move) == "Thorny" else 1

    if result == "win":
        return "win", 0, player_move.get_points(player) * multiplier
    if result == "loss":
        return "loss", LIFE_LOST * multiplier, 0
    return "tie", 0, 0


def update_score(player, result, life_lost, points):
    """Add points on a win, take away health on a loss (never below 0)."""
    if result == "win":
        player.score += points
    elif result == "loss":
        player.health = max(0, player.health - life_lost)


def calculate_result(player, opponent, player_move, opponent_move):
    """Called by Adventure.py. Plays one round, updates the player,
    prints what happened, and returns "Win", "Loss" or "Tie".
    """
    result, life_lost, points = resolve_battle(player, player_move, opponent_move)
    update_score(player, result, life_lost, points)

    print(f"You played {move_name(player_move)}. "
          f"{opponent.name} played {move_name(opponent_move)}.")
    if result == "win":
        print(f"You win! +{points} points")
    elif result == "loss":
        print(f"You lose! -{life_lost} health")
    return result.capitalize()