from game import NormalFormGame

class RepeatedGame:
    """Simulates a repeated 2x2 game between two strategies."""

    def __init__(self, game: NormalFormGame, rounds=50):
        self.game = game
        self.rounds = rounds

    def play(self, strategy1, strategy2):
        history = []

        strategy1.reset()
        strategy2.reset()

        last_action_p1 = None
        last_action_p2 = None

        for _ in range(self.rounds):
            action_p1 = strategy1.play(last_action_p2)
            action_p2 = strategy2.play(last_action_p1)

            payoff = self.game.get_payoff(action_p1, action_p2)
            history.append((action_p1, action_p2, payoff))

            last_action_p1 = action_p1
            last_action_p2 = action_p2

        return history
    

def compute_statistics(history):
    """
    Computes statistics from the game history.
    Returns average payoffs and cooperation rates for both players.
    """
    total_payoff_p1 = 0.0
    total_payoff_p2 = 0.0
    coop_p1 = 0
    coop_p2 = 0

    n_rounds = len(history)

    for action_p1, action_p2, payoff in history:
        total_payoff_p1 += payoff[0]
        total_payoff_p2 += payoff[1]

        if action_p1 == 0:
            coop_p1 += 1
        if action_p2 == 0:
            coop_p2 += 1

    avg_payoff_p1 = total_payoff_p1 / n_rounds if n_rounds > 0 else 0.0
    avg_payoff_p2 = total_payoff_p2 / n_rounds if n_rounds > 0 else 0.0

    coop_p1_rate = coop_p1 / n_rounds if n_rounds > 0 else 0.0
    coop_p2_rate = coop_p2 / n_rounds if n_rounds > 0 else 0.0

    return {
        "avg_payoff_p1": avg_payoff_p1,
        "avg_payoff_p2": avg_payoff_p2,
        "coop_p1_rate": coop_p1_rate,
        "coop_p2_rate": coop_p2_rate,
        "n_rounds": n_rounds
    }


