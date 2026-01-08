import numpy as np

from game import NormalFormGame
from strategies import AlwaysDefect
from q_learning import train_q_agent
from plotting import plot_payoffs  # we'll reuse later if we want


# Prisoner's Dilemma payoff matrix
payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

game = NormalFormGame(payoff_matrix)

# for reproducibility
np.random.seed(42)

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
