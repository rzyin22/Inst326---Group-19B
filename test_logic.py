import pytest
import Logic
from Player import Player, Rock, Paper, Scissors
from Bot import Opponent


def make_player():
    """Make a player with luck 0 so points are always the same

    Author: Kidus Girma
    """
    player = Player("Tester")
    player.luck_modifier = 0
    return player


def test_match_tie():
    """Rock against rock is a tie

    Author: Kidus Girma
    """
    result = Logic.calculate_result(make_player(), Opponent("Rookie"), Rock(), Rock())
    assert result == "Tie"


def test_match_win():
    """Rock beats scissors

    Author: Kidus Girma
    """
    result = Logic.calculate_result(make_player(), Opponent("Rookie"), Rock(), Scissors())
    assert result == "Win"

def test_match_loss():
    """Rock loses to paper

    Author: Kidus Girma
    """
    result = Logic.calculate_result(make_player(), Opponent("Rookie"), Rock(), Paper())
    assert result == "Loss"

def test_powerup():
    """A Heavy rock beats paper, then the Heavy powerup is used up

    Author: Kidus Girma
    """
    heavy_rock = Rock("Heavy")
    result = Logic.calculate_result(make_player(), Opponent("Rookie"), heavy_rock, Paper())
    assert result == "Win"
    assert heavy_rock.power_up is None

def test_winning():
    """A win adds points to the score and money to the player

    Author: Kidus Girma
    """
    player = make_player()
    Logic.calculate_result(player, Opponent("Rookie"), Rock(), Scissors())
    assert player.score == 10
    assert player.money == 55

def test_losing():
    """A loss takes away 10 health and gives no points

    Author: Kidus Girma
    """
    player = make_player()
    Logic.calculate_result(player, Opponent("Rookie"), Rock(), Paper())
    assert player.health == 65
    assert player.score == 0