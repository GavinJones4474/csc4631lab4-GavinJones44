import argparse

from settings import TEST_STARTER
if TEST_STARTER:
    from agent import HumanAgent, RandomAgent, AlphaBetaAgent,MinimaxAgent
    from game import TicTacToe
else:
    try:
        from agent_solution import HumanAgent, RandomAgent, AlphaBetaAgent,MinimaxAgent
        from game_solution import TicTacToe
        print(f"Loading solution file.")
    except:
        from agent import HumanAgent, RandomAgent, AlphaBetaAgent,MinimaxAgent
        from game import TicTacToe


def run_game(player1_type: str, player1_config:int|None,
             player2_type: str, player2_config:int|None,
             game_type: str) -> None:
    """
    Runs a game with the selected players and player settings.

    :param player1_type: Type for player one.
    :param player1_config: Settings for player one.
    :param player2_type: Type for player two.
    :param player2_config: Settings for player two.
    :param game_type: Game type.
    """

    # hardcode values here to do debugging tests
    # search_type = "GeneticAlgorithm"
    # problem_type = "BitString"

    player1_type = player1_type.lower()
    player2_type = player2_type.lower()
    game_type = game_type.lower()

    if player1_type == "human":
        p1 = HumanAgent()
    elif player1_type == "random":
        p1 = RandomAgent()
    elif player1_type == "minimax":
        depth = player1_config
        p1 = MinimaxAgent(depth)
    elif player1_type == "alphabeta":
        depth = player1_config
        p1 = AlphaBetaAgent(depth)
    else:
        raise ValueError(f"Invalid player type {player1_type}")

    if player2_type == "human":
        p2 = HumanAgent()
    elif player2_type == "random":
        p2 = RandomAgent()
    elif player2_type == "minimax":
        depth = player2_config
        p2 = MinimaxAgent(depth)
    elif player2_type == "alphabeta":
        depth = player2_config
        p2 = AlphaBetaAgent(depth)
    else:
        raise ValueError(f"Invalid player type {player2_type}")

    if game_type.lower() == "tictactoe":
        game = TicTacToe()
    else:
        raise ValueError(f"Invalid game type {game_type}")

    [result, final_board] = game.play_game([p1, p2], True)
    print(f"Game over!!!")
    if result == 1:
        print(f"Winner - Player 1 ({p1}): {game.p1}")
    elif result == -1:
        print(f"Winner - Player 2 ({p2}): {game.p2}")
    else:
        print(f"Draw")

    print("Final game state")
    game.display(final_board, False)

def main() -> None:
    """ Main program """
    parser = argparse.ArgumentParser(description="Main program to run the search.")
    parser.add_argument("-p1", "--player1_type", type=str, default="random",
                        help="Player type: random, human, minimax, alphabeta")
    parser.add_argument("-c1", "--player1_config", type=int, default=1,
                        help="Settings for player 1. Currently just the depth limit for minimax. Default: 1")
    parser.add_argument("-p2", "--player2_type", type=str, default="random",
                        help="Player type: random, human, minimax, alphabeta")
    parser.add_argument("-c2", "--player2_config", type=int, default=1,
                        help="Settings for player 2. Currently just the depth limit for minimax. Default: 1")
    parser.add_argument("-g", "--game_type", type=str, default='tictactoe',
                        help="Game type. Currently only option is tictactoe.")

    args = parser.parse_args()
    run_game(**vars(args))

if __name__ == '__main__':
    main()
