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
