from experiments import run_default_strategies
from visualization import (
    plot_payoff_heatmap,
    plot_cooperation_heatmap,
    plot_average_payoff_bar,
    plot_average_cooperation_bar,
)

if __name__ == "__main__":
    # Run tournament and get results DataFrame
    df = run_default_strategies(
        n_rounds=20,
        n_repetitions=20,
        seed=42
    )

    # Heatmaps
    plot_payoff_heatmap(df, player=1, filename="payoff_heatmap_p1.png")
    plot_payoff_heatmap(df, player=2, filename="payoff_heatmap_p2.png")

    plot_cooperation_heatmap(df, player=1, filename="coop_heatmap_p1.png")
    plot_cooperation_heatmap(df, player=2, filename="coop_heatmap_p2.png")

    # Bar charts
    plot_average_payoff_bar(df, filename="avg_payoff_bar_p1.png")
    plot_average_cooperation_bar(df, filename="avg_coop_bar_p1.png")
