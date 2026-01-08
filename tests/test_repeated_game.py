from game import NormalFormGame
from strategies import AlwaysCooperate, AlwaysDefect, TitForTat
from simulation import RepeatedGame, compute_statistics
from plotting import plot_actions, plot_payoffs

# Prisoner's Dilemma payoff matrix
payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

# Create the game and the repeated game simulator
game = NormalFormGame(payoff_matrix)
sim = RepeatedGame(game, rounds=20)


def run_matchup(strategy1, strategy2, label, actions_filename, payoffs_filename):
    """
    Runs a repeated game between two strategies, prints statistics,
    and saves action and payoff plots.
    """
    print(f"\n=== {label} ===")
    history = sim.play(strategy1, strategy2)
    stats = compute_statistics(history)
    print("Statistics:", stats)

    plot_actions(
        history,
        title=f"{label} - Player Actions Over Time",
        filename=actions_filename
    )

    plot_payoffs(
        history,
        title=f"{label} - Player Payoffs Over Time",
        filename=payoffs_filename
    )


if __name__ == "__main__":
    # 1) Always Cooperate vs Always Defect (AC vs AD)
    run_matchup(
        AlwaysCooperate(),
        AlwaysDefect(),
        label="AC vs AD",
        actions_filename="actions_ac_vs_ad.png",
        payoffs_filename="payoffs_ac_vs_ad.png"
    )

    # 2) Always Cooperate vs Always Cooperate (AC vs AC)
    run_matchup(
        AlwaysCooperate(),
        AlwaysCooperate(),
        label="AC vs AC",
        actions_filename="actions_ac_vs_ac.png",
        payoffs_filename="payoffs_ac_vs_ac.png"
    )

    # 3) Tit-for-Tat vs Always Defect (TFT vs AD)
    run_matchup(
        TitForTat(),
        AlwaysDefect(),
        label="TFT vs AD",
        actions_filename="actions_tft_vs_ad.png",
        payoffs_filename="payoffs_tft_vs_ad.png"
    )

    # 4) Tit-for-Tat vs Tit-for-Tat (TFT vs TFT)
    run_matchup(
        TitForTat(),
        TitForTat(),
        label="TFT vs TFT",
        actions_filename="actions_tft_vs_tft.png",
        payoffs_filename="payoffs_tft_vs_tft.png"
    
    )
    