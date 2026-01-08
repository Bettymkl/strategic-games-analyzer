import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def plot_payoff_heatmaps_with_rl(csv_path: str = "tournament_with_rl.csv"):
    """
    Load tournament results (including RL agent) and create
    two payoff heatmaps (Player 1 and Player 2).
    """

    # Load the tournament results
    df = pd.read_csv(csv_path)

    # Pivot tables for payoffs
    pivot_p1 = df.pivot(
        index="strategy_p1",
        columns="strategy_p2",
        values="average_payoff_p1"
    )
    pivot_p2 = df.pivot(
        index="strategy_p1",
        columns="strategy_p2",
        values="average_payoff_p2"
    )

    # --- Heatmap for Player 1 ---
    plt.figure(figsize=(8, 6))
    im1 = plt.imshow(pivot_p1.values, aspect="auto")
    plt.colorbar(im1, label="Average Payoff (Player 1)")

    plt.xticks(
        ticks=np.arange(len(pivot_p1.columns)),
        labels=pivot_p1.columns,
        rotation=45,
        ha="right"
    )
    plt.yticks(
        ticks=np.arange(len(pivot_p1.index)),
        labels=pivot_p1.index
    )

    plt.title("Player 1 Payoff Heatmap (with RL Agent)")
    plt.tight_layout()
    plt.savefig("payoff_heatmap_p1_with_rl.png")
    plt.close()

    # --- Heatmap for Player 2 ---
    plt.figure(figsize=(8, 6))
    im2 = plt.imshow(pivot_p2.values, aspect="auto")
    plt.colorbar(im2, label="Average Payoff (Player 2)")

    plt.xticks(
        ticks=np.arange(len(pivot_p2.columns)),
        labels=pivot_p2.columns,
        rotation=45,
        ha="right"
    )
    plt.yticks(
        ticks=np.arange(len(pivot_p2.index)),
        labels=pivot_p2.index
    )

    plt.title("Player 2 Payoff Heatmap (with RL Agent)")
    plt.tight_layout()
    plt.savefig("payoff_heatmap_p2_with_rl.png")
    plt.close()

    print("Saved: payoff_heatmap_p1_with_rl.png")
    print("Saved: payoff_heatmap_p2_with_rl.png")


if __name__ == "__main__":
    plot_payoff_heatmaps_with_rl()
