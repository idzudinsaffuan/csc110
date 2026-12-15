"""CSC110 Tutorial 11: Inheritance

Module Description
==================
This module contains the implementation of a simple number game.
The key class design feature here is *inheritance*, which is used to enable
different types of players, both human and computer, for the game.

Copyright and Usage Information
===============================

This file is provided solely for the personal and private use of students
taking CSC110 at the University of Toronto St. George campus. All forms of
distribution of this code, whether as given or with any changes, are
expressly prohibited. For more information on copyright for CSC110 materials,
please consult our Course Syllabus.

This file is Copyright (c) 2026 CSC110 Teaching Team
"""
from __future__ import annotations  # This is a technical import that you may ignore
import random

from python_ta.contracts import check_contracts


@check_contracts
class NumberGame:
    """A number game for two players.

    A count starts at 0. On a player's turn, they add to the count an amount
    between a set minimum and a set maximum. The player who brings the count
    to a set goal amount is the winner.

    The game can have multiple rounds.

    Instance Attributes:
     -  goal: The amount to reach in order to win the game.
     -  min_step: The minimum legal move.
     -  max_step: The maximum legal move.
     -  current: The current value of the game count.
     -  players: The two players.
     -  turn: The turn the game is on, beginning with turn 0.
              If turn is an even number, it is players[0]'s turn.
              If turn is an odd number, it is players[1]'s turn.

    Representation Invariants:
        - self.turn >= 0
        - 0 <= self.current
        - 0 < self.min_step <= self.max_step <= self.goal
    """
    goal: int
    min_step: int
    max_step: int
    current: int
    players: tuple[Player, Player]
    turn: int

    def __init__(self, goal: int, min_step: int, max_step: int,
                 player0: Player, player1: Player) -> None:
        """Initialize this NumberGame.

        Preconditions:
            - 0 < min_step <= max_step <= goal
        """
        self.goal = goal
        self.min_step = min_step
        self.max_step = max_step
        self.current = 0
        self.players = (player0, player1)
        self.turn = 0

    def play(self) -> None:
        """Play this NumberGame.

        Print out the moves of the game, as well as who won at the end.
        """
        print('Player 0 | Player 1 | count')
        print('-------- | -------- | -----')
        print('         |          | 0    ')

        while self.current < self.goal:
            self.play_one_turn()

        # When the loop ends, the player who went one turn before is the winner.
        print(f'\nAnd Player {(self.turn - 1) % 2} is the winner!!!')

    def play_one_turn(self) -> None:
        """Play a single turn in this NumberGame.

        Determine whose move it is, get their move, and update the current
        total as well as the number of the turn we are on.
        Print the move and the new total.
        """
        next_player = self.turn % 2 #check if it is odd or even
        amount = self.players[next_player].move( #access the player's status (?), move is one of the method on class Player
            self.current,
            self.min_step,
            self.max_step,
            self.goal
        )
        self.current += amount
        self.turn += 1

        # We use some string formatting to display the game moves.
        # Don't worry about the exact formatting here.
        if next_player == 0:
            print(f'{amount: <8} |          | {self.current: <5}')
        else:
            print(f'         | {amount: <8} | {self.current: <5}')


# TODO: Write classes Player (parent), RandomPlayer, and UserPlayer.

class Player:
    """Class for Player(s) is NumberGame

    Instance Attributes:
    - current = Current value of the game count
    - min_step = Minimum legal move
    - max_step = Maximum legal move
    - goal = Amount to reach in order to win the game

    Representation Invariant:
    - 0 <= self.current
    - 0 <= self.min_step <= self.max_step <= self.goal
    -
    """
    def __init__(self):
        self.current = int
        self.min_step = int
        self.max_step = int
        self.goal = int

    def move(self, current: int, min_step: int, max_step: int, goal: int) -> None:
        """Add the input value to the current value of the game
        """
        raise NotImplementedError

class RandomPlayer(Player):
    def __init__(self):
        self.current = int
        self.min_step = int
        self.max_step = int
        self.goal = int

    def move(self, current: int, min_step: int, max_step: int, goal: int) -> None:
        """Add the input value to the current value of the game
        """

class UserPlayer(Player):
    def __init__(self):
        self.current = int
        self.min_step = int
        self.max_step = int
        self.goal = int

    def move(self, current: int, min_step: int, max_step: int, goal: int) -> None:
        """Add the input value to the current value of the game
        """



def run_example_game() -> None:
    """Run an example game."""
    game = NumberGame(21, 1, 3, ..., ...)
    game.play()





game1 = NumberGame(8, -1, 8, x, y)
