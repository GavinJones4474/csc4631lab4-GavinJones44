from __future__ import annotations

import random
import numpy as np
from abc import ABC, abstractmethod
from typing import TypeVar, Generic

# makes the state both immutable and hashable
T = TypeVar("T", bound=tuple)

class Agent(ABC, Generic[T]):
    """
    Base agent for a game.

    The main method for this class is get_action which takes in a Game object and the
    current state of the game and returns an action. Subclasses should override this method.
    This class also contains an attribute for the max depth limit which can be used with Minimax.
    """
    def __init__(self):
        self.depth_limit = 0

    @abstractmethod
    def get_action(self, game: Game, current_state: T) -> str:
        """
        Returns an action for the current game state.

        :param current_state: Current state of the game.
        :param game: Game object with operations for viewing and manipulating the game state.
        :return: Action to take in the current game state.
        """
        pass


class Game(ABC, Generic[T]):
    """
    Abstract class that represents a simple game.

    A Game object performs operations on a state which is a tuple that
    could contain information about the board, current score, players, etc.
    """

    @abstractmethod
    def actions(self, current_state: T) -> list[str]:
        """
        Returns the actions (moves) available at the current state.

        :param current_state: Current state of the game.
        :return:  List of actions (i.e., legal moves).
        """
        raise NotImplementedError

    @abstractmethod
    def result(self, current_state: T, action: str) -> T:
        """
        Returns the resulting state of taking the action in the current_state.

        :param current_state: Current state of the game.
        :param action: Legal move available at the given state.
        :return: State that results after performing the action
        """
        raise NotImplementedError

    @abstractmethod
    def utility(self, current_state: T, player: str) -> float:
        """
        Returns the utility score for this state.

        If the current state is a terminal state, this method returns that actual
        utility score of that state as either -1, 0, or 1 for a loss, draw, or win.
        If the current state is not terminal, this method returns an estimated
        utility score whose value is greater than -1 and less than 1.

        :param current_state: Current state of the game.
        :param player: Player id that corresponds to the max player in the Minimax algorithm. The
        utility score is calculated with respect to this player.
        :return: Utility score if the current state is terminal and estimated utility score if it is not.
        """
        raise NotImplementedError

    @abstractmethod
    def is_terminal(self, current_state: T) -> bool:
        """
        Checks if the game is terminal.

        A terminal state is a state where there are no more moves left or there is a winner.

        :param current_state: Current state of the game.
        :return: True or False if the game is over
        """
        raise NotImplementedError

    @abstractmethod
    def to_move(self, current_state: T) -> str:
        """
        Returns whose turn it is.

        :param current_state: Current state of the game.
        :return: ID of the player whose move is next.
        """
        raise NotImplementedError

    @abstractmethod
    def display(self, current_state: T, print_player: bool = False, player: Agent|None = None) -> None:
        """
        Displays the state of the game.

        This can include the board, current score, current player's turn, etc.

        :param current_state: Current state of the game.
        :param print_player: Whether to print the player information.
        :param player: Agent object for the current player.
        """
        raise NotImplementedError

    def __repr__(self):
        return '<{}>'.format(self.__class__.__name__)

    @abstractmethod
    def new_game(self) -> T:
        """
        Starts a new game by returning a new state.

        :return: New game state.
        """
        raise NotImplementedError

    def play_game(self, players: list[Agent], display:bool) -> [float, T]:
        """
        Plays an n-person, move-alternating game.

        :param players: List of players.
        :param display: Whether to show the board state while playing.
        :return: The utility of the final board in relation to player 1 and the final board state.
        """
        initial = self.new_game()
        state = initial
        while True:
            for player in players:
                if display:
                    self.display(state, True, player)
                new_state = state
                # if an invalid move is entered then result() will return the same state
                # so keep trying to get a valid move
                while new_state == state:
                    move = player.get_action(self, state)
                    if display:
                        print(f"Move entered: {move}")
                    new_state = self.result(state, move)
                state = new_state
                if self.is_terminal(state):
                    player1 = self.to_move(initial)
                    return [self.utility(state, player1),state]


class TicTacToe(Game[tuple[str,...]]):
    """
    Class that represents a Tic Tac Toe game.

    The methods of this class assume a game state that is a 1D list of
    symbols that represent 'X', 'O', and empty ('#') tiles on a TicTacToe board.
    For example, current_state = ['X','#','O','O','X','#','#','O','X'] is:
    |'X'|'#'|'O'|
    |'O'|'X'|'#'|
    |'#'|'O'|'X'|
    The actions are the values '1' to '9' and represent selecting the different
    tiles of the board.
    |'1'|'2'|'3'|
    |'4'|'5'|'6'|
    |'7'|'8'|'9'|
    """

    def __init__(self):
        """
        Initializes a new game of TicTacToe
        """
        super().__init__()
        self.p1 = 'X'
        self.p2 = 'O'
        self.empty = '#'
        # size of the board
        self.size = 3

    def actions(self, current_state: tuple[str,...]) -> list[str]:
        """
        Returns a list of possible actions left from 1-9.

        Each action represent a possible place to move on the board.
        :param current_state: Tiles of the TicTacToe board.
        :return: List of possible actions as strings ranging from 1-9
        """

        return [str(i + 1) for i in range(len(current_state)) if current_state[i] == self.empty]

    def result(self, current_state: tuple[str,...], action:str) -> tuple[str,...]:
        """
        Executes an action by the current player.

        :param current_state: Tiles of the TicTacToe board.
        :param action: A value from 1-9, which indicates which tile to select.
        :return: Next state of the game after executing the action or the same state if
        the action was invalid.
        """
        current_player = self.to_move(current_state)
        index = int(action) - 1
        if current_state[index] != self.empty:
            print(f"Error, action {action} not valid for state {current_state}.\nPlease try again:")
            return current_state
        new_state = list(current_state)
        new_state[index] = current_player
        return tuple(new_state)

    def winner(self, current_state: tuple[str,...]) -> str|None:
        """
        Checks if there is winner.

        Checks if a line can be form on the board with one of the player symbols.

        :param current_state: Tiles of the TicTacToe board.
        :return: None if no winner, else the player symbol ('X' or 'O') of the winner
        """
        # look at all the rows
        for r in range(self.size):
            elements = [current_state[i] for i in range(r * self.size,r * self.size + self.size, 1)]
            if elements[0] != self.empty and all(x == elements[0] for x in elements):
                return elements[0]

        # look at all the columns
        for c in range(self.size):
            elements = [current_state[i] for i in range(c, len(current_state), self.size)]
            if elements[0] != self.empty and all(x == elements[0] for x in elements):
                return elements[0]

        #\ diagonal
        elements = [current_state[i + i * self.size] for i in range(self.size)]
        if elements[0] != self.empty and all(x == elements[0] for x in elements):
            return elements[0]

        #/ diaganoal
        elements = [current_state[self.size - i - 1 + i * self.size] for i in range(self.size)]
        if elements[0] != self.empty and all(x == elements[0] for x in elements):
            return elements[0]
        return None

    def is_terminal(self, current_state: tuple[str,...]) -> bool:
        """
        Checks if the game is over either b/c there is a winner or there are no more move left.

        :param current_state: Tiles of the TicTacToe board.
        :return: True or False if the game is over
        """
        w = self.winner(current_state)
        return w == self.p1 or w == self.p2 or current_state.count(self.empty) == 0

    def estimated_utility(self, current_state: tuple[str,...], player: str) -> float:
        """
        Returns an estimated utility score for the current state with reference
        to player.

        This method should return a value greater than -1 and less than 1.

        :param current_state: Tiles of the TicTacToe board.
        :param player: Player to compute the score in reference to.
        :return: Estimate utility score of the current state.
        """
        random_utility = False
        if random_utility:
            return random.uniform(-0.5, 0.5)
        else:
            # TODO Implemented code to produce an estimated utility for non-terminal states.
            #  You MUST add comments that describe what you algorithm for generating the
            #  estimated utility is doing.
            opponent = self.p1 if player == self.p2 else self.p2
            board = [current_state[i:i + 3] for i in range(0, 9, 3)]

            # All rows, columns, diagonals
            lines = []
            lines.extend(board)  # rows
            lines.extend(zip(*board))  # columns
            lines.append([board[i][i] for i in range(3)])  # main diagonal
            lines.append([board[i][2 - i] for i in range(3)])  # anti-diagonal

            player1, player2 = 0, 0  # weighted scores

            for line in lines:
                if opponent in line and player in line:
                    continue  # blocked line
                if line.count(player) == 2 and line.count(self.empty) == 1:
                    player1 += 3
                elif line.count(player) == 1 and line.count(self.empty) == 2:
                    player1 += 1
                elif line.count(opponent) == 2 and line.count(self.empty) == 1:
                    player2 += 3
                elif line.count(opponent) == 1 and line.count(self.empty) == 2:
                    player2 += 1

            score = player1 - player2
            return max(-1, min(1, score / 12))  # normalize

    def utility(self, current_state: tuple[str,...], player: str) -> float:
        """
        Returns the utility score for this state.

        If the current state is a terminal state, this method returns that actual
        utility score of that state as either -1, 0, or 1 for a loss, draw, or win.
        If the current state is not terminal, this method returns an estimated
        utility score whose value is greater than -1 and less than 1.

        :param current_state: Tiles of the TicTacToe board.
        :param player: Player to compute the score in reference to.
        :return: Utility score if the current state is terminal, estimate utility score if it is not.

        """
        if player is None:
            raise ValueError("You must set the player before calling utility")
        # utility score
        if self.is_terminal(current_state):
            w = self.winner(current_state)
            if w is None or w == self.empty:
                # game over but no winner
                return 0
            else:
                return 1 if w == player else -1
        # estimated utility score
        else:
            return self.estimated_utility(current_state, player)

    def to_move(self, current_state: tuple[str,...]) -> str:
        """
        Returns whose turn it is.

        :param current_state: Tiles of the TicTacToe board .
        :return: Symbol for the player whose go it is.
        """
        # if the number of moves for p1 and p2 are the same then its p1's turn
        if current_state.count(self.p1) == current_state.count(self.p2):
            return self.p1
        # if the number of moves for p1 is greater than p2, then it's p2's turn
        elif current_state.count(self.p1) > current_state.count(self.p2):
            return self.p2
        else:
            raise ValueError(f"Error, current state is not valid for state {current_state}")

    def display(self, current_state: tuple[str,...], print_player: bool = True,
                player:Agent|None = None) -> None:
        """
        Prints the TicTacToe board and player information.

        :param current_state: Tiles of the TicTacToe board.
        :param print_player: Whether to print the player info
        :param player: Agent object for the current player
        """
        if print_player:
            if Agent is not None:
                print(f"Current player({player}): {self.to_move(current_state)}")
            else:
                print(f"Current player: {self.to_move(current_state)}")
        res = ""
        for i in range(self.size):
            for j in range(self.size):
                res += current_state[i * self.size + j] + '|'
            res += "\n"
        print(res)

    def new_game(self) -> tuple[str, ...]:
        """
        Starts a new game by returning a new state.

        :return: State of a new game.
        """
        return tuple([self.empty for _ in range(self.size * self.size)])

