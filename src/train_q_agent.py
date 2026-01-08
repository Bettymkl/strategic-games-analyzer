import pickle
import random
import numpy as np

from game import NormalFormGame
from q_learning import QLearningAgent
from strategies import TitForTat

# Reproducibility 
SEED = 42
random.seed(SEED)
np.random.seed(SEED)


def train_q_agent(
    opponent_cls,
    n_episodes: int = 600,
    n_rounds: int = 20,
    alpha: float = 0.1,
    gamma: float = 0.95,
    epsilon: float = 0.1,
):
    """
    Train a Q-learning agent against a fixed opponent strategy.

    Parameters
    ----------
    opponent_cls : type
        Class of the opponent strategy (e.g. TitForTat).
    n_episodes : int
        Number of training episodes.
    n_rounds : int
        Number of rounds per episode.
    alpha, gamma, epsilon : float
        Q-learning hyperparameters.

    Returns
    -------
    agent : QLearningAgent
        Trained Q-learning agent.
    """
    # Prisoner's Dilemma payoff matrix:
    # rows = player 1 actions (C, D), cols = player 2 actions (C, D)
    payoff_matrix = [
        [[3, 3], [0, 5]],  # P1 cooperates
        [[5, 0], [1, 1]],  # P1 defects
    ]
    game = NormalFormGame(payoff_matrix)

    agent = QLearningAgent(alpha=alpha, gamma=gamma, epsilon=epsilon)

    for _ in range(n_episodes):
        opponent = opponent_cls()
        opponent.reset()
        agent.start_episode()

        last_action_p1 = None
        last_action_p2 = None

        for _ in range(n_rounds):
            action_p1 = agent.play(last_action_p2)
            action_p2 = opponent.play(last_action_p1)

            payoff = game.get_payoff(action_p1, action_p2)
            reward = payoff[0]  # reward for P1 / Q-learning agent

            agent.update(reward, last_action_p2)

            last_action_p1 = action_p1
            last_action_p2 = action_p2

    return agent


if __name__ == "__main__":
    trained_agent = train_q_agent(TitForTat)

    with open("trained_q_agent.pkl", "wb") as f:
        pickle.dump(trained_agent, f)

    print("Training finished! RL agent saved to trained_q_agent.pkl")

