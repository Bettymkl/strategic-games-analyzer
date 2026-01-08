from game import NormalFormGame

payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

game = NormalFormGame(payoff_matrix)

print(game.get_payoff(0, 0))  # expect [3 3]
print(game.get_payoff(0, 1))  # expect [0 5]
print(game.get_payoff(1, 0))  # expect [5 0]
print(game.get_payoff(1, 1))  # expect [1 1]
