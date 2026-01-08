import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_payoff_heatmaps(df):
    """
    Produces two heatmaps:
        1. Average payoff for Player 1
        2. Average payoff for Player 2
    """

    # Pivot tables for the heatmaps
    pivot_p1 = df.pivot(index="strategy_p1",
                        columns="strategy_p2",
                        values="average_payoff_p1")

    pivot_p2 = df.pivot(index="strategy_p1",
                        columns="strategy_p2",
                        values="average_payoff_p2")

    # --- Heatmap for Player 1 ---
    plt.figure(figsize=(8, 6))
    sns.heatmap(pivot_p1, annot=True, cmap="viridis",
                fmt=".2f", linewidths=.5)
    plt.title("Average Payoff Heatmap (Player 1)")
    plt.xlabel("Strategy P2")
    plt.ylabel("Strategy P1")
    plt.tight_layout()
    plt.savefig("payoff_heatmap_p1.png", dpi=300)
    plt.close()

    # --- Heatmap for Player 2 ---
    plt.figure(figsize=(8, 6))
    sns.heatmap(pivot_p2, annot=True, cmap="viridis",
                fmt=".2f", linewidths=.5)
    plt.title("Average Payoff Heatmap (Player 2)")
    plt.xlabel("Strategy P2")
    plt.ylabel("Strategy P1")
    plt.tight_layout()
    plt.savefig("payoff_heatmap_p2.png", dpi=300)
    plt.close()

    print("Saved payoff heatmaps as:")
    print(" → payoff_heatmap_p1.png")
    print(" → payoff_heatmap_p2.png")
