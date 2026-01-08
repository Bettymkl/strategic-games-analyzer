import os
import pandas as pd
import matplotlib.pyplot as plt

def main() -> None:
    # Path setup
    src_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(src_dir)
    results_dir = os.path.join(project_root, "results")

    csv_path = os.path.join(results_dir, "tournament_with_rl.csv")

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"{csv_path} not found. Run experiments first to generate the CSV."
        )

    # Load data
    df = pd.read_csv(csv_path)

    # Compute average payoff of Player 1 by strategy
    avg_payoffs = (
        df.groupby("strategy_p1")["average_payoff_p1"]
        .mean()
        .sort_values()
    )

    # Plot
    plt.figure(figsize=(8, 5))
    avg_payoffs.plot(kind="bar")
    plt.ylabel("Average payoff (Player 1)")
    plt.xlabel("Strategy")
    plt.title("Average Payoff of Player 1 by Strategy")
    plt.tight_layout()

    # Save plot
    out_path = os.path.join(results_dir, "avg_payoff_bar_p1.png")
    plt.savefig(out_path)
    plt.close()

    print(f"[OK] Saved avg payoff bar at: {out_path}")

if __name__ == "__main__":
    main()
