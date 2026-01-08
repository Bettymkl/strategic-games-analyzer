from experiments import run_default_strategies
from plot_payoff_heatmaps import plot_payoff_heatmaps

if __name__ == "__main__":
    df = run_default_strategies(
        n_rounds=20,
        n_repetitions=20,
        seed=42
    )

    print("Generating payoff heatmaps...")
    plot_payoff_heatmaps(df)
