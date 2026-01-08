import numpy as np
import random
from game import NormalFormGame

# Reproducibility
SEED = 42
random.seed(SEED)
np.random.seed(SEED)


class QLearningAgent:
    """ 
    Q-learning agent for the repeated Prisoner's Dilemma.

    State = opponent's last action:
        0 = no previous action (first round)
        1 = opponent cooperated last round (action 0)
        2 = opponent defected last round (action 1)

    Actions:
        0 = Cooperate
        1 = Defect
    """

    def __init__(self, alpha=0.1, gamma=0.95, epsilon=0.1):
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.q_table = np.zeros((3, 2))  # 3 states × 2 actions
        self.last_state = 0
        self.last_action = None

    def _state_from_opponent_action(self, opponent_last_action):
        if opponent_last_action is None:
            return 0
        elif opponent_last_action == 0:
            return 1
        else:
            return 2

    def _select_action(self, state):
        # ε-greedy policy
        if np.random.rand() < self.epsilon:
            return np.random.choice([0, 1])  # explore
        return int(np.argmax(self.q_table[state]))  # exploit

    def start_episode(self):
        """Reset before each training episode."""
        self.last_state = 0
        self.last_action = None

    def reset(self):
        """Reset before evaluation (keeps Q-table intact)."""
        self.last_state = 0
        self.last_action = None

    def play(self, opponent_last_action):
        """Choose action based on opponent’s last action."""
        state = self._state_from_opponent_action(opponent_last_action)
        action = self._select_action(state)

        self.last_state = state
        self.last_action = action

        return action

    def update(self, reward, opponent_last_action_next):
        """Update Q-values using Q-learning."""
        next_state = self._state_from_opponent_action(opponent_last_action_next)

        old_value = self.q_table[self.last_state, self.last_action]
        best_next = np.max(self.q_table[next_state])

        new_value = (1 - self.alpha) * old_value + self.alpha * (
            reward + self.gamma * best_next
        )

        self.q_table[self.last_state, self.last_action] = new_value

    def set_epsilon(self, epsilon):
        """Set exploration rate."""
        self.epsilon = epsilon
