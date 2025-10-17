import sys
from abc import ABC, abstractmethod
from typing import Generic
from random import choice
from game import Game, T

from settings import TEST_STARTER
if TEST_STARTER:
    from game import Game, Agent
else:
    try:
        from game_solution import Game, Agent
        print(f"Loading solution file.")
    except ImportError:
        from game import Game, Agent

class RandomAgent(Agent):
    """
    Agent that performs a random action.
    """
    def __str__(self):
        return "Random agent:"

    def get_action(self, game: Game, current_state: T) -> str:
        """
        Returns a random action for the current game state.

        :param current_state: Current state of the game.
        :param game: Game object with operations for viewing and manipulating the game state.
        :return: Action to take in the current game state.
        """
        return choice(game.actions(current_state))


class HumanAgent(Agent):
    """
    Agent that asks the user which action to take.
    """
    def __str__(self):
        return "Human agent:"

    def get_action(self, game: Game, current_state: T) -> str:
        """
        Returns an action for the current game state specified by user input.

        :param current_state: Current state of the game.
        :param game: Game object with operations for viewing and manipulating the game state.
        :return: Action to take in the current game state.
        """
        prompt = f"Enter a move {game.actions(current_state)}: "
        move = input(prompt)
        return move


class MinimaxAgent(Agent):
    """
    Agent that used depth-limited Minimax to select an action.
    """
    def __init__(self, depth_limit: int = 0):
        super().__init__()
        self.depth_limit = depth_limit
        self.player = None

    def get_action(self, game: Game, current_state: T) -> str:
        """
        Returns an action for the current game state using minimax search.

        :param current_state: Current state of the game.
        :param game: Game object with operations for viewing and manipulating the game state.
        :return: Action to take in the current game state.
        """
        return self.minimax_search(game, current_state)

    def minimax_search(self, game: Game, current_state: T) -> str:
        """
        Start of the Minimax algorithm

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :return: Action to take in the current game state.
        """

        self.player = game.to_move(current_state)
        value, action = self.max_value(game, current_state, 1)
        return action

    def max_value(self, game: Game, current_state: T, depth: int) -> [float, str]:
        """
        Recursive function to find the max of possible successors.

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :param depth: Current depth.
        :return: Action to take in the current game state.
        """
        # TODO: Implement this method
        if game.is_terminal(current_state) or depth > self.depth_limit:
            return game.utility(current_state, self.player), None
        v = -float("inf")
        for action in game.actions(current_state):
            next_state = game.result(current_state, action)
            v2, a2 = self.min_value(game, next_state, depth + 1)
            if v2 > v:
                v, move = v2, action
        return v, move

    def min_value(self, game: Game, current_state: T, depth: int) -> [float, str]:
        """
        Recursive function to find the min of possible successors.

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :param depth: Current depth.
        :return: Action to take in the current game state.
        """
        # TODO: Implement this method
        if game.is_terminal(current_state) or depth > self.depth_limit:
            return game.utility(current_state, self.player), None
        v = float("inf")
        for action in game.actions(current_state):
            next_state = game.result(current_state, action)
            v2, a2 = self.max_value(game, next_state, depth + 1)
            if v2 < v:
                v, move = v2, action
        return v, move

    def __str__(self):
        return "Minimax depth: "+str(self.depth_limit)


class AlphaBetaAgent(Agent):
    """
    Agent that used depth-limited Alpha-Beta Minimax to select an action.
    """
    def __init__(self, depth_limit: int = 0):
        super().__init__()
        self.depth_limit = depth_limit
        self.player = None

    def get_action(self, game: Game, current_state: T) -> str:
        """
        Returns an action for the current game state using minimax search.

        :param current_state: Current state of the game.
        :param game: Game object with operations for viewing and manipulating the game state.
        :return: Action to take in the current game state.
        """
        return self.minimax_search(game, current_state)

    def minimax_search(self, game: Game, current_state: T) -> str:
        """
        Start of the Minimax algorithm

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :return: Action to take in the current game state.
        """

        self.player = game.to_move(current_state)
        if self.player is None:
            # Fallback — assume the next to move is X or the one with fewer marks
            x_count = current_state.count('X')
            o_count = current_state.count('O')
            self.player = 'X' if x_count == o_count else 'O'
        value, action = self.max_value(game, current_state, 0, float('-inf'), float('inf'))
        return action

    def max_value(self, game: Game, current_state: T, depth: int,
                  alpha: float, beta: float) -> [float, str]:
        """
        Recursive function to find the max of possible successors.

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :param depth: Current depth.
        :param alpha: Largest value seen on this path.
        :param beta: Smallest value seen on this path.
        :return: Action to take in the current game state.
        """
        # TODO: Implement this method
        if depth >= self.depth_limit or game.is_terminal(current_state):
            return game.utility(current_state, self.player), None
        v = float('-inf')
        move = None
        for action in game.actions(current_state):
            v2, a2 = self.min_value(game, game.result(current_state, action), depth + 1, alpha, beta)
            if v2 > v:
                v, move = v2, action
            alpha = max(alpha, v)
            if v >= beta:
                break
        return v, move


    def min_value(self, game: Game, current_state: T, depth: int,
                  alpha: float, beta: float) -> [float, str]:
        """
        Recursive function to find the min of possible successors.

        :param current_state: Current state of the game.
        :param game: Game object with operations that are useful for a Minimax search.
        :param depth: Current depth.
        :param alpha: Largest value seen on this path.
        :param beta: Smallest value seen on this path.
        :return: Action to take in the current game state.
        """
        # TODO: Implement this method
        if depth >= self.depth_limit or game.is_terminal(current_state):
            return game.utility(current_state, self.player), None
        v = float('inf')
        move = None
        for action in game.actions(current_state):
            v2, a2 = self.max_value(game, game.result(current_state, action), depth + 1, alpha, beta)
            if v2 < v:
                v, move = v2, action
            beta = min(beta, v)
            if v <= alpha:
                break
        return v, move

    def __str__(self):
        return "AlphaBeta depth: "+str(self.depth_limit)

