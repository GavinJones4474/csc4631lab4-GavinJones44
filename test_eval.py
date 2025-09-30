from settings import TEST_STARTER
if TEST_STARTER:
    from agent import MinimaxAgent, RandomAgent
    from game import Agent, TicTacToe
else:
    try:
        from agent_solution import MinimaxAgent, RandomAgent
        from game_solution import Agent, TicTacToe
        print(f"Loading solution file.")
    except ImportError:
        from agent import MinimaxAgent, RandomAgent
        from game import Agent, TicTacToe


"""
Tests your estimated_utility() method by running MinimaxAgent at depth 1 against a 
Random agent 1000 times with Minimax going first and then with random going first. 
Because Minimax is at depth 1, it will rarely search to the terminal state and must 
rely on its ability to estimate the utility of a non-terminal state. If your estimated utility 
is not implemented (i.e., returning the default random number), minimax may win a higher 
percentage when it goes first, but will win about 50% when it goes second. If your estimated 
utility is implemented and provides a reasonable estimate of the utility of a non-terminal 
state, minimax should win a higher percentage of games regardless of whether it goes first 
or second. Note that you do not have to get as high a win rate as shown, but it should be 
noticeably different from the default random implementation of estimated_utility().
"""
def run_simulation(game: TicTacToe, players: list[Agent], num_runs: int):
    """
    Simulates a number of runs between two player agents.

    :param game: Game object that has operators for running the game.
    :param players: Agents that are used to get actions for the players.
    :param num_runs: How many use to do.
    """
    wins = [0, 0]
    for i in range(num_runs):
        [result, _] = game.play_game(players, False)
        # player 1 won
        if result == 1:
            wins[0] += 1
        # player 2 won
        elif result == -1:
            wins[1] += 1

    print(f"Results: ")
    print(f"Players: {[str(p) for p in players]}")
    print(f"[Wins,Losses]: {wins}")


def main():
    """
    Simulates a number of runs between Minimax and a random agent.

    Simulates games where Minimax goes first and games where random goes first.
    """
    game = TicTacToe()
    num_runs = 1000
    # depth limit
    d = 1
    run_simulation(game, [MinimaxAgent(d), RandomAgent()], num_runs)
    run_simulation(game, [RandomAgent(), MinimaxAgent(d)], num_runs)


if __name__ == '__main__':
    main()
