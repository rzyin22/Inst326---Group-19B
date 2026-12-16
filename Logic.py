"""Decide rock-paper-scissors logic for Ultimate Rock Paper Scissors.

Works out who wins each round, applies the powerups on both moves, and
updates the player's score, health and money

"""

import Shop

# Which move each move beats
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

LIFE_LOST = 10             # Health lost on a normal loss
CARBON_FIBER_FACTOR = 0.5  # Carbon Fiber halves the health lost


def move_name(move):
    """Get the name of a move

    Author: Kidus Girma

    Arguments:
        move: A move object like Rock(), a move class like Rock, or a string like "Rock"

    Returns:
        String: "rock", "paper", or "scissors"

    ValueError: If move is None or is not rock, paper, or scissors
    """
    if move is None:
        raise ValueError("No move was chosen (None has appeared). Debug Bot.choose_move")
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
    """Get the powerup on a move

    Author: Kidus Girma

    Arguments:
        move: The move to check

    Returns:
        String or None: The powerup's name, like "Thorny", or None if the
            move has no powerup
    """
    return getattr(move, "power_up", None)


def decide_winner(player_move, opponent_move):
    """Compare two moves using normal rock-paper-scissors rules

    Author: Kidus Girma

    Powerups are ignored here

    Arguments:
        player_move (Move): The player's move
        opponent_move (Move): The opponent's move

    Returns:
        String: "win", "loss", or "tie", from the player's side
    """
    mine = move_name(player_move)
    theirs = move_name(opponent_move)
    if mine == theirs:
        return "tie"
    if BEATS[mine] == theirs:
        return "win"
    return "loss"


def apply_heavy(result, player_move, opponent_move):
    """Let a Heavy rock beat paper, once

    Author: Kidus Girma

    Arguments:
        result (str): The result so far ("win", "loss", or "tie")
        player_move (Move): The player's move
        opponent_move (Move): The opponent's move

    Returns:
        String: The new result. A player's Heavy rock that lost to paper
            becomes "win". An opponent's Heavy rock that lost to the
            player's paper becomes "loss"
    """

    mine = move_name(player_move)
    theirs = move_name(opponent_move)
    if result == "loss" and mine == "rock" and theirs == "paper" and get_power_up(player_move) == "Heavy":
        player_move.remove_PU()
        return "win"
    if result == "win" and theirs == "rock" and mine == "paper" and get_power_up(opponent_move) == "Heavy":
        opponent_move.remove_PU()
        return "loss"
    return result


def apply_karambit(result, player_move, opponent_move):
    """Let a Karambit turn a tie into a win

    Author: Kidus Girma

    Arguments:
        result (String): The result so far ("win", "loss", or "tie")
        player_move: The player's move
        opponent_move: The opponent's move

    Returns:
        String: The new result. If only the player has a Karambit, a tie becomes "win". If only the opponent has one, it becomes
            "loss". If both or neither have one, it stays "tie".
    """
    if result != "tie":
        return result
    mine = get_power_up(player_move) == "Karambit"
    theirs = get_power_up(opponent_move) == "Karambit"
    if mine and not theirs:
        return "win"
    if theirs and not mine:
        return "loss"
    return result


def life_lost_on_loss(player_move, opponent_move):
    """Work out how much health the player loses when they lose a round

    Author: Kidus Girma

    Starts at LIFE_LOST. The player's Thorny doubles it, the opponent's
    Thorny doubles it, and the player's Carbon Fiber halves it

    Arguments:
        player_move (Move): The player's move
        opponent_move (Move): The opponent's move

    Returns:
        Integer: The health the player loses.
    """
    life_lost = LIFE_LOST
    if get_power_up(player_move) == "Thorny":
        life_lost *= 2
    if get_power_up(opponent_move) == "Thorny":
        life_lost *= 2
    if get_power_up(player_move) == "Carbon Fiber":
        life_lost *= CARBON_FIBER_FACTOR
    return int(life_lost)


def resolve_battle(player, player_move, opponent_move):
    """Decide one round, including powerups. Our group's main algorithm (HEART OF ALGORITHIM)

    Author: Kidus Girma

    The steps run in the same order, so every round has one
    clear result:
        1. decide_winner() gives the normal result
        2. apply_heavy() lets a Heavy rock beat paper, once
        3. apply_karambit() lets a Karambit turn a tie into a win
        4. A win earns the move's get_points(player), doubled by Thorny
           A loss costs life_lost_on_loss(). A tie does nothing

    Arguments:
        player (Player): The human player. get_points() uses their luck
        player_move (Move): The player's move
        opponent_move (Move): The opponent's move

    Returns:
        tuple (result, life_lost, points): result is a str and
            life_lost and points are ints. For example, a Thorny rock
            against scissors gives ("win", 0, 20)
    """
    result = decide_winner(player_move, opponent_move)
    result = apply_heavy(result, player_move, opponent_move)
    result = apply_karambit(result, player_move, opponent_move)

    if result == "win":
        points = player_move.get_points(player)
        if get_power_up(player_move) == "Thorny":
            points *= 2
        return "win", 0, points
    if result == "loss":
        return "loss", life_lost_on_loss(player_move, opponent_move), 0
    return "tie", 0, 0


def money_earned(result, player_move):
    """Work out the money the player gets after a round.

    Author: Kidus Girma

    Arguments:
        result (str): "win", "loss", or "tie".
        player_move (Move): The player's move.

    Returns:
        Int: Shop.WIN_REWARD for a win, doubled by Shiny. 0 for a loss
            or a tie.
    """
    if result != "win":
        return 0
    if get_power_up(player_move) == "Shiny":
        return Shop.WIN_REWARD * 2
    return Shop.WIN_REWARD


def update_score(player, result, life_lost, points):
    """Apply one round's result to the player

    Author: Kidus Girma

    Arguments:
        player (Player): The human player
        result (str): "win", "loss", or "tie"
        life_lost (int): Health to take away on a loss
        points (int): Points to add on a win

    """
    if result == "win":
        player.score += points
    elif result == "loss":
        player.health = max(0, player.health - life_lost)


def calculate_result(player, opponent, player_move, opponent_move):
    """Play one round for Adventure.py

    Author: Kidus Girma
    Technique: sequence unpacking (6)

    Arguments:
        player: The human player
        opponent: The current opponent
        player_move: The player's move
        opponent_move: The opponent's move

    Returns:
        String: "Win", "Loss", or "Tie".

    ValueError: If either move is None (see move_name()).
    """
    my_power = get_power_up(player_move)
    their_power = get_power_up(opponent_move)

    result, life_lost, points = resolve_battle(player, player_move, opponent_move)
    update_score(player, result, life_lost, points)
    money = money_earned(result, player_move)
    player.earn_money(money)

    mine = move_name(player_move)
    theirs = move_name(opponent_move)
    if my_power:
        mine += f" ({my_power})"
    if their_power:
        theirs += f" ({their_power})"
    print(f"You played {mine}. {opponent.name} played {theirs}.")
    if result == "win":
        print(f"You win! +{points} points, +${money}")
    elif result == "loss":
        print(f"You lose! -{life_lost} health")
    return result.capitalize()
