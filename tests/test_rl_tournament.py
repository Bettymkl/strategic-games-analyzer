from experiments import run_tournament, default_prisoners_dilemma_game, default_strategies
import pandas as pd

if __name__ == "__main__":
    game = default_prisoners_dilemma_game()

    strategies = default_strategies(include_rl=True)

    df = run_tournament(
        game,
        strategies,
        n_rounds=20,
        n_repetitions=20
    )

    print(df)
    df.to_csv("tournament_with_rl.csv", index=False)
    print("Saved tournament results with RL agent.")

