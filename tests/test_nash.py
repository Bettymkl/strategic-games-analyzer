from game import NormalFormGame
# Prisoner's Dilemma payoff matrix
payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

game = NormalFormGame(payoff_matrix)

print("Pure-strategy Nash equilibria:", game.find_pure_nash_equilibria())
