"""
Shop.py
after every match the player goes to the shop and can upgrade their moves
each upgrade bumps the move up a stage and gives +5 base points (max is stage 3)
the shop also sells 3 random powerups each visit
"""
import json
import random
from pathlib import Path

UPGRADE_COST = 15  # gets multiplied by stage so 1->2 is $15 and 2->3 is $30
WIN_REWARD = 20    # how much money you get for winning a match
POWERUP_COST = 25  # same price for every powerup


def upgrade_cost(move):
    """figures out how much it costs to upgrade a move
    Args:
        move (Move): rock, paper, or scissors object from the player
    Returns: int
    Author: Efieson Estifanos

    """
    return UPGRADE_COST * move.stage


def show_moves(player):
    """prints how much money the player has and the stage/cost for each move
    Args:
        player (Player)
    Side effect: prints the shop menu
    Author: Efieson Estifanos

    """
    print(f"Money: ${player.money}")
    for move in [player.rock, player.paper, player.scissors]:
        name = type(move).__name__  # gets "Rock", "Paper", etc.
        if move.stage >= 3:
            print(f"{name} - stage {move.stage} (MAX) | powerup: {move.power_up}")
        else:
            print(f"{name} - stage {move.stage} | upgrade cost: ${upgrade_cost(move)} | powerup: {move.power_up}")


def upgrade(player, move_input):
    """upgrades a move if the player has enough money
    Args:
        player (Player)
        move_input (str): "rock", "paper", or "scissors"
    Side effect: takes the player's money, upgrades the move, prints what happened
    Author: Efieson Estifanos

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


def make_stock(player):
    """picks up to 3 random powerups to sell, only for moves that don't have one yet
    Args:
        player (Player)
    Returns: list of (move_input, powerup) tuples, like ("rock", "Heavy")
    Author: Efieson Estifanos

    """
    options = []
    for move_input in ["rock", "paper", "scissors"]:
        move = player.get_move(move_input)
        if not move.power_up:
            for powerup in move.eligible_powerups:
                options.append((move_input, powerup))
    return random.sample(options, min(3, len(options)))


def show_powerups(stock):
    """prints the powerups for sale with a number to pick them by
    Args:
        stock (list): (move_input, powerup) tuples from make_stock
    Side effect: prints the powerup menu
    Author: Efieson Estifanos
    TECHNIQUE CLAIMED: json.loads() (12)

    """
    data = json.loads(Path('game_data.json').read_text())  # can't use open() here bc the shop's open() replaces it
    print(f"Powerups (${POWERUP_COST} each):")
    if not stock:
        print("None for sale right now")
    for number, (move_input, powerup) in enumerate(stock, start=1):
        print(f"{number}. {powerup} {move_input} - {data['PU_descriptions'][powerup]}")


def buy_powerup(player, stock, number):
    """buys a powerup from the stock and puts it on its move
    Args:
        player (Player)
        stock (list): (move_input, powerup) tuples from make_stock
        number (int): the number next to the powerup in the menu
    Side effect: takes the player's money, adds the powerup, removes it from the stock
    Author: Efieson Estifanos

    """
    move_input, powerup = stock[number - 1]
    move = player.get_move(move_input)
    if move.power_up:  # check this first so we don't take their money for nothing
        print(f"Your {move_input} already has {move.power_up}!")
        return
    try:
        player.spend_money(POWERUP_COST)
    except ValueError as e:
        print(e)
        return
    move.set_power_up(powerup)
    stock.pop(number - 1)
    print(f"{move_input.capitalize()} now has {powerup}!")


def open(player):
    """opens the shop, keeps looping until the player types leave
    Args:
        player (Player)
    Side effect: asks for input and prints the shop stuff
    Author: Efieson Estifanos
    TECHNIQUE CLAIMED: list comprehension (8)

    """
    stock = make_stock(player)  # made once so it stays the same until they leave
    shop_open = True
    while shop_open:
        print("\n----- SHOP -----")
        show_moves(player)
        show_powerups(stock)
        choice = input("Type rock, paper, or scissors to upgrade, a number to buy a powerup, or leave to exit:\n").strip().lower()
        if choice == "leave":
            shop_open = False
        elif choice in ["rock", "paper", "scissors"]:
            upgrade(player, choice)
        elif choice in [str(n) for n in range(1, len(stock) + 1)]:
            buy_powerup(player, stock, int(choice))
        else:
            print("Invalid input. please enter rock, paper, scissors, a powerup number, or leave")
