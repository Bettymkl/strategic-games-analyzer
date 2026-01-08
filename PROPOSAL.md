# Strategic Games Analyzer: Cooperation and Learning in the Repeated Prisoner's Dilemma

## Project Category
Simulation & Modeling, Game Theory

## Problem Statement / Motivation
This project aims to bring fundamental concepts from game theory to life through a Python-based simulation framework focused on repeated strategic interaction. It will use the repeated Prisoner’s Dilemma as a canonical example to study the tension between individual incentives and collective cooperation.
The project will investigate how cooperation and defection emerge, stabilize or collapse over
time when interactions are repeated.

To address this question, the project will implement several classical game-theoretic strategies,
including Always Cooperate, Always Defect, Tit-for-Tat, and Grim Trigger and evaluate them within a repeated-game tournament framework. Their long-run payoffs and cooperation rates will be compared to illustrate how conditional strategies based on reciprocity can sustain cooperation, while unconditional strategies often fail.

In addition, the project will integrate an adaptive reinforcement learning agent based on tabular Q-learning. Comparing this learning agent to classical rule-based strategies will allow the project to identify the conditions under which cooperation emerges, stabilizes or collapses in repeated strategic interactions.

## Planned Approach and Technologies

The core will be implemented in **Python 3.10+**, with:

- **NumPy** for numerical computation and payoff structures.
- **Pandas** for organizing simulation results and tournament outcomes.
- **Matplotlib** for visualizations (payoff and cooperation heatmaps, bar charts, actions plots).
- A custom **Q-learning agent** implemented from scratch using a tabular approach (no external reinforcement libraries)
- A modular architecture with separate modules for games definitions, strategies, simulation, experiments and visualization.

Experiments are conducted through a round-robin tournament framework, generating CSV files and figures that are reused for analysis and in the technical report.

## Expected Challenges 

Main challenges include designing a clean and modular architecture for strategies and simulations, ensuring statistically meaningful experiments (sufficient
repetitions, controlled random seeds, aggregation of results), and correctly implementing and evaluating a Q-learning agent within a repeated-game setting. These challenges are addressed by: 

- Structuring the codebase into clearly separated modules for games, strategies, simulation, experiments and visualization.
- Fixing random seeds and averaging outcomes over multiple repetitions to ensure robustness and reproducibility of results.
- Iteratively validating the RL agent on simple settings before running larger tournaments.

## Success Criteria

The project is considered successful if:
- Repeated games can be simulated consistently between any pair of implemented strategies.
- Payoff and cooperation heatmaps can be generated to summarize long-run outcomes across strategy profiles.
- The reinforcement learning agent’s behavior and performance can be visualized and compared directly to classical game-theoretic strategies.
- The codebase runs reliably via a single entry point, is reproducible, and is organized in a clear and professional repository structure.

## Stretch Goals
If time permits, the project may be extended by:

- Exploring alternative parameter settings for the Q-learning agent (e.g., learning rate or discount factor) to study their impact on strategic behavior.

- Extending the simulation framework to additional repeated 2×2 games or alternative payoff structures.
