class AlwaysCooperate:
    """A strategy that always cooperates in a game."""
    def reset(self):
        pass
    def play(self, opponent_last_action):
        return 0

class AlwaysDefect:
    """A strategy that always defects in a game."""
    def reset(self):
        pass
    def play(self, opponent_last_action):
        return 1

class TitForTat:
    """A strategy that starts by cooperating and then mimics the opponent's last action."""
    def __init__(self):
        self.last_opponent_action = 0
    def reset(self):
        self.last_opponent_action = 0
    def play(self, opponent_last_action):
        if opponent_last_action is not None:
            self.last_opponent_action = opponent_last_action
        return self.last_opponent_action

class GrimTrigger:
    """A strategy that cooperates until the opponent defects once, then always defects."""
    def __init__(self):
        self.cooperating = True
    def reset(self):
        self.cooperating = True
    def play(self, opponent_last_action):
        if opponent_last_action == 1:
            self.cooperating = False
        return 0 if self.cooperating else 1

class QLearningWrapper:
    """Wraps a trained Q-learning agent so it can be used as a strategy."""
    def __init__(self, trained_agent):
        self.agent = trained_agent
        self.last_action_opponent = None

    def reset(self):
        self.agent.start_episode()
        self.last_action_opponent = None

    def play(self, opponent_last_action):
        self.last_action_opponent = opponent_last_action
        return self.agent.play(opponent_last_action)
