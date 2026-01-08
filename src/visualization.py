import matplotlib.pyplot as plt
import numpy as np


def _make_pivot(df, value_col, index_col="strategy_p1", col_col="strategy_p2"):
    """
    Helper function to create a pivot table for heatmaps.
    Rows = strategy_p1, Columns = strategy_p2
    """
    pivot = df.pivot(index=index_col, columns=col_col, values=value_col)
    return pivot


def plot_heatmap(df, value_col, title, filename, vmin=None, vmax=None):
    """
    Generic heatmap for a metric (e.g. average_payoff_p1, cooperation_rate_p1).
    Saves the figure to 'filename'.
    """
    pivot = _make_pivot(df, value_col)
    strategies = list(pivot.index)
    data = pivot.values

    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(data, vmin=vmin, vmax=vmax)

    # Axis labels
    ax.set_xticks(np.arange(len(strategies)))
    ax.set_yticks(np.arange(len(strategies)))
    ax.set_xticklabels(strategies, rotation=45, ha="right")
    ax.set_yticklabels(strategies)

    # Annotate cells with values
    for i in range(len(strategies)):
        for j in range(len(strategies)):
            val = data[i, j]
            ax.text(j, i, f"{val:.2f}", ha="center", va="center", color="black")

    ax.set_title(title)
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)
    print(f"Saved heatmap: {filename}")


def plot_payoff_heatmap(df, player=1, filename="payoff_heatmap_p1.png"):
    """
    Heatmap of average payoffs for a given player (1 or 2) across strategy matchups.
    """
    if player == 1:
        col = "average_payoff_p1"
        title = "Average Payoff Heatmap (Player 1)"
    else:
        col = "average_payoff_p2"
        title = "Average Payoff Heatmap (Player 2)"

    plot_heatmap(df, value_col=col, title=title, filename=filename)


def plot_cooperation_heatmap(df, player=1, filename="coop_heatmap_p1.png"):
    """
    Heatmap of cooperation rates for a given player (1 or 2) across strategy matchups.
    """
    if player == 1:
        col = "cooperation_rate_p1"
        title = "Cooperation Rate Heatmap (Player 1)"
    else:
        col = "cooperation_rate_p2"
        title = "Cooperation Rate Heatmap (Player 2)"

    plot_heatmap(df, value_col=col, title=title, filename=filename,
                 vmin=0.0, vmax=1.0)


def plot_average_payoff_bar(df, filename="avg_payoff_bar_p1.png"):
    """
    Bar chart of *overall* average payoff for each strategy when it plays as Player 1.
    """
    grouped = df.groupby("strategy_p1")["average_payoff_p1"].mean()

    strategies = list(grouped.index)
    values = grouped.values

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(np.arange(len(strategies)), values)
    ax.set_xticks(np.arange(len(strategies)))
    ax.set_xticklabels(strategies, rotation=45, ha="right")
    ax.set_ylabel("Average Payoff (Player 1)")
    ax.set_title("Overall Average Payoff by Strategy (as Player 1)")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)
    print(f"Saved bar chart: {filename}")


def plot_average_cooperation_bar(df, filename="avg_coop_bar_p1.png"):
    """
    Bar chart of *overall* average cooperation rate for each strategy as Player 1.
    """
    grouped = df.groupby("strategy_p1")["cooperation_rate_p1"].mean()

    strategies = list(grouped.index)
    values = grouped.values

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(np.arange(len(strategies)), values)
    ax.set_xticks(np.arange(len(strategies)))
    ax.set_xticklabels(strategies, rotation=45, ha="right")
    ax.set_ylabel("Cooperation Rate (Player 1)")
    ax.set_title("Overall Cooperation Rate by Strategy (as Player 1)")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)
    print(f"Saved bar chart: {filename}")
