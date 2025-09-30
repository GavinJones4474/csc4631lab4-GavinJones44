from time import time
from colorama import Fore

from settings import TEST_STARTER
if TEST_STARTER:
    from agent import AlphaBetaAgent,MinimaxAgent
    from game import Agent, Game, TicTacToe
else:
    try:
        from agent_solution import AlphaBetaAgent,MinimaxAgent
        from game_solution import Agent, Game, TicTacToe
        print(f"Loading solution file.")
    except ImportError:
        from agent import AlphaBetaAgent,MinimaxAgent
        from game import Agent, Game, TicTacToe
"""
Tests whether your depth limits are working correctly for the MinimaxAgent and 
AlphaBetaAgent. This does not require you to implement the estimated_utility() method 
in the TicTacToe class. The tests are broken up into board states that are 1 to 6 moves 
away from an endgame. If a board is one move away from a win, a Minimax agent of depth 
one should be able to search to that terminal state and return the optimal move. The same 
applies to boards that are 2, 3, etc. moves from a terminal state and Minimax agents of 
depth 2, 3, etc. This also measures the time to find a move for the MinimaxAgent and the 
AlphaBetaAgent. The AlphaBetaAgent’s time should be almost a power of magnitude faster 
than the MinimaxAgent.

"""

def test_depth1(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where the next action results in a win.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    # One step from winning
    actions1 = [['8'], ['5'], ['2'], ['5'], ['5'], ['2'], ['6'], ['5'], ['5'], ['5'], ['5']]
    test_states1 = [('#', '#', '#', '#', 'O', 'O', 'X', '#', 'X'),
                    ('#', '#', '#', 'X', '#', 'X', '#', 'O', 'O'),
                    ('X', '#', 'X', '#', 'O', 'O', '#', '#', '#'),
                    ('X', 'O', '#', '#', '#', '#', '#', 'O', 'X'),
                    ('#', 'O', 'X', '#', '#', '#', 'X', 'O', '#'),
                    ('O', '#', 'O', 'X', '#', 'X', '#', '#', 'X'),
                    ('X', 'X', 'O', '#', '#', '#', '#', 'X', 'O'),
                    ('X', '#', '#', 'O', '#', 'O', 'X', '#', 'X'),
                    ('X', 'O', '#', '#', '#', '#', 'X', 'O', 'X'),
                    ('O', '#', '#', '#', '#', 'X', 'X', 'X', 'O'),
                    ('#', '#', 'O', 'X', '#', '#', 'O', 'X', 'X')]
    print("Testing depth 1: One step from winnning.")
    agent.depth_limit = 1
    test_states(agent, game, test_states1, actions1, print_states)


def test_depth2(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where there will be a loss in the next two actions.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    # Two steps from a loss
    actions2 = [['8'], ['6'], ['5'], ['5'], ['7'], ['5'], ['5'], ['3']]
    test_states2 = [('X', '#', '#', 'X', '#', '#', 'O', '#', 'O'),
                    ('X', '#', 'O', '#', 'X', '#', '#', '#', 'O'),
                    ('#', 'X', 'O', '#', '#', '#', 'O', '#', 'X'),
                    ('O', '#', '#', '#', '#', '#', 'X', 'X', 'O'),
                    ('X', 'O', '#', 'X', '#', '#', '#', '#', '#'),
                    ('X', '#', '#', 'O', '#', '#', '#', '#', 'X'),
                    ('#', '#', 'O', 'X', '#', 'X', '#', '#', '#'),
                    ('#', '#', '#', '#', 'O', 'X', '#', '#', 'X')]

    print("Testing depth 2: Two steps from a lose.")
    agent.depth_limit = 2
    test_states(agent, game, test_states2, actions2, print_states)


def test_depth3(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where there will be win in three actions.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    # Three steps from a win
    actions3 = [['7'], ['5']]
    test_states3 = [('X', 'O', 'X', '#', '#', '#', '#', '#', 'O'),
                    ('O', 'X', '#', 'X', '#', '#', 'O', '#', '#')]
    agent.depth_limit = 3
    print("Testing depth 3: Three steps from a win.")
    test_states(agent, game, test_states3, actions3, print_states)


def test_depth4(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where there will be loss in four actions.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    # Four steps from a loss
    actions4 = [['1', '9'], ['3', '7'], ['2', '4', '6', '8'], ['2', '4', '6', '8']]
    test_states4 = [('#', '#', 'O', '#', 'X', '#', 'X', '#', '#'),
                    ('O', '#', '#', '#', 'X', '#', '#', '#', 'X'),
                    ('#', '#', 'X', '#', 'O', '#', 'X', '#', '#'),
                    ('X', '#', '#', '#', 'O', '#', '#', '#', 'X')]

    print("Testing depth 4: Four steps from a lose.")
    agent.depth_limit = 4
    test_states(agent, game, test_states4, actions4, print_states)


def test_depth5(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where there will be win in five actions.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    # Five steps from a win
    actions5 = [['3', '8', '9'], ['6', '7', '9']]
    test_states5 = [('O', '#', '#', '#', '#', '#', 'X', '#', '#'),
                    ('O', '#', 'X', '#', '#', '#', '#', '#', '#')]
    print("Testing depth 5: Five steps from a win.")
    agent.depth_limit = 5
    test_states(agent, game, test_states5, actions5, print_states)


def test_depth6(agent: Agent, game: Game, print_states: bool = False):
    """
    Tests minimax for boards where there will be loss in six actions.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    print("Testing depth 6: Six steps from a lose.")
    # Six steps to avoid losing
    actions6 = [['5'], ['5']]
    test_states6 = [('X', '#', '#', '#', '#', '#', '#', '#', '#'),
                    ('#', '#', '#', '#', '#', '#', '#', '#', 'X')]

    print("Test six steps from losing")
    agent.depth_limit = 6
    test_states(agent, game, test_states6, actions6, print_states)


def test_states(agent: Agent, game: Game, states: list[tuple[str,...]], actions: list[list[str]], print_states: bool):
    """
    Helper method for testing Minimax at different depths.

    :param agent: Agent to test.
    :param game: Game object.
    :param states: List of game states to test.
    :param actions: List of actions to compare to.
    :param print_states: Whether to print out the board state.
    """
    print_states = False
    for i, t in enumerate(states):
        print(f"\tTesting state {i} for {agent}")
        a = agent.get_action(game, t)
        if a in actions[i]:
            print(f"{Fore.GREEN}\tReturned expected action: {a} {Fore.RESET}")
            if print_states:
                game.display(t, True)
        else:
            print(f"{Fore.RED}\tReturned action: {a} {Fore.RESET}")
            print(f"{Fore.RED}\tExpected action: {actions[i]} {Fore.RESET}")
            # always print the state if there is an error
            game.display(t, True)
        print()


def run_tests(agent: Agent, game: Game, print_states: bool):
    """
    Runs the agent at depths 1 to 6 for different board states and checks the resulting action.

    :param agent: Agent to test.
    :param game: Game object.
    :param print_states: Whether to print out the board state.
    """
    test_depth1(agent, game, print_states)
    test_depth2(agent, game, print_states)
    test_depth3(agent, game, print_states)
    test_depth4(agent, game, print_states)
    test_depth5(agent, game, print_states)
    test_depth6(agent, game, print_states)


def main():
    """
    Test to see if minimax and alpha-beta minimax are producing the correct
    actions for states are different depths. Also reports on the time difference
    between minimax and alpha-beta minimax.
    """
    print_states = True
    mini = MinimaxAgent()
    aba = AlphaBetaAgent()
    game = TicTacToe()

    print("\n----------Running basic Minimax---------\n")
    start = time()
    run_tests(mini, game, print_states)
    mini_time = time() - start

    print("\n----------Running basic AlphaBeta Minimax---------\n")
    start = time()
    run_tests(aba, game, print_states)
    aba_time = time() - start

    print(f"Time for basic Minimax tests: {mini_time}")
    print(f"Time for basic AlphaBeta tests: {aba_time}")

if __name__ == '__main__':
    main()
