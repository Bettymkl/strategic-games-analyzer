import numpy as np

from game import NormalFormGame
from strategies import AlwaysDefect, TitForTat
from q_learning import train_q_agent
from simulation import RepeatedGame, compute_statistics

# Prisoner's Dilemma payoff matrix
payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

game = NormalFormGame(payoff_matrix)

# for reproducibility
np.random.seed(42)

# 1) Train Q-learning agent vs Always Defect
agent, episode_avg_rewards = train_q_agent(
    game,
    opponent_cls=AlwaysDefect,
    n_episodes=200,
    n_rounds=20,
    alpha=0.1,
    gamma=0.95,
    epsilon=0.1,
)

print("First 5 average rewards:", episode_avg_rewards[:5])
print("Last 5 average rewards:", episode_avg_rewards[-5:])
print("Learned Q-table:")
print(agent.q_table)

# 2) Evaluate the trained agent (no exploration)
agent.set_epsilon(0.0)

sim = RepeatedGame(game, rounds=20)

print("\n=== Evaluation: Q-learning vs Always Defect ===")
history_q_vs_ad = sim.play(agent, AlwaysDefect())
stats_q_vs_ad = compute_statistics(history_q_vs_ad)
print("Stats Q vs AD:", stats_q_vs_ad)

print("\n=== Evaluation: Q-learning vs Tit-for-Tat ===")
history_q_vs_tft = sim.play(agent, TitForTat())
stats_q_vs_tft = compute_statistics(history_q_vs_tft)
print("Stats Q vs TFT:", stats_q_vs_tft)
