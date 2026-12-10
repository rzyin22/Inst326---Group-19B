import Player
"""
Shop.py
after every match the player goes to the shop and can upgrade their moves
each upgrade bumps the move up a stage and gives +5 base points (max is stage 3)
TODO: add powerups to the shop (have to fix the __power_up stuff in Player.py first)
"""

UPGRADE_COST = 15  # gets multiplied by stage so 1->2 is $15 and 2->3 is $30
WIN_REWARD = 20    # how much money you get for winning a match


def upgrade_cost(move):
    """figures out how much it costs to upgrade a move
    Args:
        move (Move): rock, paper, or scissors object from the player
    Returns: int
    """
    return UPGRADE_COST * move.stage


def show_moves(player):
    """prints how much money the player has and the stage/cost for each move
    Args:
        player (Player)
    Side effect: prints the shop menu
    """
    print(f"Money: ${player.money}")
    for move in [player.rock, player.paper, player.scissors]:
        name = type(move).__name__  # gets "Rock", "Paper", etc. (can't use print(move) bc __str__ is broken rn)
        if move.stage >= 3:
            print(f"{name} - stage {move.stage} (MAX)")
        else:
            print(f"{name} - stage {move.stage} | upgrade cost: ${upgrade_cost(move)}")


def upgrade(player, move_input):
    """upgrades a move if the player has enough money
    Args:
        player (Player)
        move_input (str): "rock", "paper", or "scissors"
    Side effect: takes the player's money, upgrades the move, prints what happened
    """
    move = player.get_move(move_input)
    if move.stage >= 3:  # check this first so we don't take their money for nothing
        print("That move is already at max stage!")
        return
    try:
        player.spend_money(upgrade_cost(move))
    except ValueError as e:  # spend_money throws this if they're broke
        print(e)
        return
    move.set_stage()
    print(f"{move_input.capitalize()} upgraded to stage {move.stage}!")


def open(player):
    """opens the shop, keeps looping until the player types leave
    Args:
        player (Player)
    Side effect: asks for input and prints the shop stuff
    """
    shop_open = True
    while shop_open:
        print("\n----- SHOP -----")
        show_moves(player)
        choice = input("Type rock, paper, or scissors to upgrade, or leave to exit:\n").lower()
        if choice == "leave":
            shop_open = False
        elif choice in ["rock", "paper", "scissors"]:
            upgrade(player, choice)
        else:
            print("Invalid input. please enter rock, paper, scissors, or leave")
