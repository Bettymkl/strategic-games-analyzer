from experiments import run_default_strategies

if __name__ == "__main__":
    # Run tournament with default strategies on standard Prisoner's Dilemma
    df = run_default_strategies(
        n_rounds=20,
        n_repetitions=20,
        seed=42
    )

    # Print full raw results
    print("Full results:\n")
    print(df)

    # Print only the most important columns
    print("\nSummary (payoffs and cooperation rates):\n")
    print(
        df[
            [
                "strategy_p1",
                "strategy_p2",
                "average_payoff_p1",
                "average_payoff_p2",
                "cooperation_rate_p1",
                "cooperation_rate_p2",
            ]
        ]
    )

