import itertools
import os
import pickle
from pathlib import Path

import numpy as np
import pandas as pd

from game import NormalFormGame
from strategies import (
    AlwaysCooperate,
    AlwaysDefect,
    TitForTat,
    GrimTrigger,
    QLearningWrapper,
)
from simulation import RepeatedGame, compute_statistics
from visualization import (
    plot_payoff_heatmap,
    plot_cooperation_heatmap,
    plot_average_payoff_bar,
    plot_average_cooperation_bar,
)
from plotting import plot_actions


# -----------------------------
# Tournament + data generation
# -----------------------------

def get_strategy_name(strategy_cls) -> str:
    return strategy_cls.__name__


def run_single_matchup(
    game,
    strategy_cls1,
    strategy_cls2,
    n_rounds: int = 20,
    n_repetitions: int = 30,
    seed: int | None = None,
) -> dict:
    """
    Runs a repeated game between two strategy CLASSES multiple times.
    Returns aggregated statistics for the matchup.
    """
    rng = np.random.default_rng(seed)

    sim = RepeatedGame(game, rounds=n_rounds)

    total_payoff_p1 = 0.0
    total_payoff_p2 = 0.0
    total_cooperations_p1 = 0.0
    total_cooperations_p2 = 0.0

    for _ in range(n_repetitions):
        # Make each repetition deterministic (and different) while staying reproducible.
        # This helps if any strategy internally relies on np.random.
        rep_seed = int(rng.integers(0, 2**31 - 1))
        np.random.seed(rep_seed)

        s1 = strategy_cls1()
        s2 = strategy_cls2()

        history = sim.play(s1, s2)
        stats = compute_statistics(history)

        total_payoff_p1 += stats["avg_payoff_p1"]
        total_payoff_p2 += stats["avg_payoff_p2"]
        total_cooperations_p1 += stats["coop_p1_rate"]
        total_cooperations_p2 += stats["coop_p2_rate"]

    avg_payoff_p1 = total_payoff_p1 / n_repetitions
    avg_payoff_p2 = total_payoff_p2 / n_repetitions
    avg_coop_rate_p1 = total_cooperations_p1 / n_repetitions
    avg_coop_rate_p2 = total_cooperations_p2 / n_repetitions

    return {
        "strategy_p1": get_strategy_name(strategy_cls1),
        "strategy_p2": get_strategy_name(strategy_cls2),
        "average_payoff_p1": avg_payoff_p1,
        "average_payoff_p2": avg_payoff_p2,
        "cooperation_rate_p1": avg_coop_rate_p1,
        "cooperation_rate_p2": avg_coop_rate_p2,
        "n_rounds": n_rounds,
        "n_repetitions": n_repetitions,
    }


def run_tournament(
    game,
    strategy_classes: list,
    n_rounds: int = 20,
    n_repetitions: int = 30,
    seed: int | None = None,
) -> pd.DataFrame:
    """Runs a round-robin tournament among all strategy classes."""
    results = []

    for cls1, cls2 in itertools.product(strategy_classes, repeat=2):
        # Deterministic per matchup seed to keep reproducible while avoiding identical streams
        matchup_seed = None
        if seed is not None:
            key = f"{get_strategy_name(cls1)}__vs__{get_strategy_name(cls2)}"
            matchup_seed = (abs(hash(key)) + seed) % (2**31 - 1)

        results.append(
            run_single_matchup(
                game,
                cls1,
                cls2,
                n_rounds=n_rounds,
                n_repetitions=n_repetitions,
                seed=matchup_seed,
            )
        )

    return pd.DataFrame(results)


def default_prisoners_dilemma_game():
    """Returns the standard Prisoner's Dilemma."""
    payoff_matrix = [
        [[3, 3], [0, 5]],
        [[5, 0], [1, 1]],
    ]
    return NormalFormGame(payoff_matrix)


def _load_trained_agent(pkl_path: Path):
    with pkl_path.open("rb") as f:
        return pickle.load(f)


def default_strategies(include_rl: bool = False) -> list:
    """
    Returns the default strategy list.
    If include_rl=True, it tries to load a trained Q-learning agent and wrap it as a CLASS.
    """
    strategies = [AlwaysCooperate, AlwaysDefect, TitForTat, GrimTrigger]

    if include_rl:
        project_root = Path(__file__).resolve().parent.parent
        pkl_path = project_root / "trained_q_agent.pkl"

        if pkl_path.exists():
            agent = _load_trained_agent(pkl_path)

            class TrainedQLearning(QLearningWrapper):
                def __init__(self):
                    super().__init__(agent)

            strategies.append(TrainedQLearning)
        else:
            print("WARNING: trained_q_agent.pkl not found – RL agent not included.")

    return strategies


def run_default_strategies(
    n_rounds: int = 20,
    n_repetitions: int = 30,
    seed: int | None = None,
    include_rl: bool = False,
) -> pd.DataFrame:
    """Run a full tournament with default strategies (optionally including the RL agent)."""
    game = default_prisoners_dilemma_game()
    strategies = default_strategies(include_rl=include_rl)

    return run_tournament(
        game,
        strategies,
        n_rounds=n_rounds,
        n_repetitions=n_repetitions,
        seed=seed,
    )


# -----------------------------
# Results saving + plots
# -----------------------------

def run_and_save_all_results(include_rl: bool = True):
    """
    Runs tournaments (classical and optionally with RL), saves results to CSV,
    and generates heatmaps, bar charts, and action plots.
    """

    # Run tournaments
    df_classical = run_default_strategies(include_rl=False, n_rounds=20, n_repetitions=30, seed=42)

    df_with_rl = None
    if include_rl:
        df_with_rl = run_default_strategies(include_rl=True, n_rounds=20, n_repetitions=30, seed=42)

    # Ensure results directory exists
    results_dir = Path(__file__).resolve().parent.parent / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    # Save CSVs
    classical_csv = results_dir / "tournament_classical.csv"
    df_classical.to_csv(classical_csv, index=False)
    print(f"Saved tournament CSV: {classical_csv}")

    if df_with_rl is not None:
        rl_csv = results_dir / "tournament_with_rl.csv"
        df_with_rl.to_csv(rl_csv, index=False)
        print(f"Saved tournament CSV: {rl_csv}")

    # --- Heatmaps (classical) ---
    plot_payoff_heatmap(df_classical, player=1, filename=str(results_dir / "payoff_heatmap_p1.png"))
    plot_payoff_heatmap(df_classical, player=2, filename=str(results_dir / "payoff_heatmap_p2.png"))

    plot_cooperation_heatmap(df_classical, player=1, filename=str(results_dir / "coop_heatmap_p1.png"))
    plot_cooperation_heatmap(df_classical, player=2, filename=str(results_dir / "coop_heatmap_p2.png"))

    # --- Heatmaps (with RL) ---
    if df_with_rl is not None:
        plot_payoff_heatmap(df_with_rl, player=1, filename=str(results_dir / "payoff_heatmap_p1_with_rl.png"))
        plot_payoff_heatmap(df_with_rl, player=2, filename=str(results_dir / "payoff_heatmap_p2_with_rl.png"))

        plot_cooperation_heatmap(df_with_rl, player=1, filename=str(results_dir / "coop_heatmap_p1_with_rl.png"))
        plot_cooperation_heatmap(df_with_rl, player=2, filename=str(results_dir / "coop_heatmap_p2_with_rl.png"))

    # --- Bar charts ---
    plot_average_payoff_bar(df_classical, filename=str(results_dir / "avg_payoff_bar_p1.png"))
    plot_average_cooperation_bar(df_classical, filename=str(results_dir / "avg_coop_bar_p1.png"))

    if df_with_rl is not None:
        plot_average_payoff_bar(df_with_rl, filename=str(results_dir / "avg_payoff_bar_p1_with_rl.png"))
        plot_average_cooperation_bar(df_with_rl, filename=str(results_dir / "avg_coop_bar_p1_with_rl.png"))

    # --- Action plots (examples) ---
    game = default_prisoners_dilemma_game()
    sim = RepeatedGame(game, rounds=20)

    matchups = [
        (AlwaysCooperate, AlwaysCooperate, "actions_ac_vs_ac.png"),
        (AlwaysCooperate, AlwaysDefect, "actions_ac_vs_ad.png"),
        (TitForTat, AlwaysDefect, "actions_tft_vs_ad.png"),
        (TitForTat, TitForTat, "actions_tft_vs_tft.png"),
    ]

    for s1, s2, fname in matchups:
        history = sim.play(s1(), s2())
        plot_actions(history, filename=str(results_dir / fname))

    print("\n[OK] All plots and CSV files generated.\n")


if __name__ == "__main__":
    run_and_save_all_results(include_rl=True)
