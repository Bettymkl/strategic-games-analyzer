import matplotlib.pyplot as plt

def plot_actions(history, title="Player Actions Over Time", filename="actions_plot.png"):
    """
    Plots the actions of two players over time and saves the figure to a file.
    """
    actions_p1 = [entry[0] for entry in history]
    actions_p2 = [entry[1] for entry in history]
    
    plt.figure(figsize=(10, 4))
    plt.plot(actions_p1, label='Player 1 Actions', marker='o')
    plt.plot(actions_p2, label='Player 2 Actions', marker='x')
    plt.ylim(-0.2, 1.2)
    plt.yticks([0, 1], ['Cooperate', 'Defect'])
    plt.xlabel('Round')
    plt.ylabel('Actions')
    plt.title(title)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    
    plt.savefig(filename)
    plt.close()
    print(f"Saved plot: {filename}")


def plot_payoffs(history, title="Player Payoffs Over Time", filename="payoffs_plot.png"):
    """
    Plots the payoffs of two players over time and saves the figure to a file.
    """
    payoffs_p1 = [entry[2][0] for entry in history]
    payoffs_p2 = [entry[2][1] for entry in history]

    plt.figure(figsize=(10, 4))
    plt.plot(payoffs_p1, label='Player 1 Payoffs', marker='o')
    plt.plot(payoffs_p2, label='Player 2 Payoffs', marker='x')
    plt.xlabel('Round')
    plt.ylabel('Payoffs')
    plt.title(title)
    plt.legend
