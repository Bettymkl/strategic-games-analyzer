import numpy as np

class NormalFormGame:
    """A class to represent a normal form game with two players.
    Players: Player 1 and Player 2
    Attributes: 0 = Cooperate (C), 1 = Defect (D)
    """

    def __init__(self, payoff_matrix):
        """
        payoff_matrix is a 2x2x2 numpy array 
        where payoff_matrix[i][j] = [payoff_player1, payoff_player2]
        for Player 1 choosing action i and Player 2 choosing action j.
        """
        self.payoff_matrix = np.array(payoff_matrix)

    def get_payoff(self, action_p1, action_p2):
        """Returns the payoffs for both players given their actions."""
        return self.payoff_matrix[action_p1][action_p2]

    def best_response_player1(self):
        """Returns the best response actions for Player 1 given Player 2's actions."""
        best_responses = []
        for action_p2 in [0, 1]:
            payoff_if_0 = self.payoff_matrix[0][action_p2][0]
            payoff_if_1 = self.payoff_matrix[1][action_p2][0]

            if payoff_if_0 > payoff_if_1:
                best_responses.append(0)
            elif payoff_if_1 > payoff_if_0:
                best_responses.append(1)
            else:
                best_responses.append([0, 1])

        return best_responses

    def best_response_player2(self):
        """Returns the best response actions for Player 2 given Player 1's actions."""
        best_responses = []
        for action_p1 in [0, 1]:
            payoff_if_0 = self.payoff_matrix[action_p1][0][1]
            payoff_if_1 = self.payoff_matrix[action_p1][1][1]

            if payoff_if_0 > payoff_if_1:
                best_responses.append(0)
            elif payoff_if_1 > payoff_if_0:
                best_responses.append(1)
            else:
                best_responses.append([0, 1])

        return best_responses
    
    def find_pure_nash_equilibria(self):
        """Finds all pure strategy Nash equilibria in the game."""
        nash_equilibria = []
        # Best response check for each action profile
        br1=self.best_response_player1()
        br2=self.best_response_player2()

        # Loop through all action profiles
        for action_p1 in [0, 1]:
            for action_p2 in [0, 1]:
                # For player 1 to be best responding
                br1_to_p2 = br1[action_p2]
                if isinstance(br1_to_p2, list):
                    p1_best = action_p1 in br1_to_p2
                else:
                    p1_best = action_p1 == br1_to_p2
                # For player 2 to be best responding
                br2_to_p1 = br2[action_p1]
                if isinstance(br2_to_p1, list):
                    p2_best = action_p2 in br2_to_p1
                else:
                    p2_best = action_p2 == br2_to_p1
                
                # Nash equilibrium if both are best responding
                if p1_best and p2_best:
                    nash_equilibria.append((action_p1, action_p2))
        return nash_equilibria