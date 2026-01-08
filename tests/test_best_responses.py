from game import NormalFormGame

# Prisoner's Dilemma payoff matrix
payoff_matrix = [
    [[3, 3], [0, 5]],
    [[5, 0], [1, 1]]
]

game = NormalFormGame(payoff_matrix)

print("Best responses Player 1:", game.best_response_player1())
print("Best responses Player 2:", game.best_response_player2())
