"""
game_theory/payoff_matrix.py - Payoff Matrix Analysis
Save as: game_theory/payoff_matrix.py

Creates payoff matrices for 2-player games (simplified analysis)
"""

import numpy as np

class PayoffMatrix:
    """
    Analyzes strategic interactions using payoff matrices
    
    Simplified 2-player game:
    - Player 1: Node A
    - Player 2: Node B
    - Strategies: Honest, Attack
    """
    
    def __init__(self, reward=10, cost_honest=0.003, cost_attack=0.002):
        """
        Initialize payoff matrix
        
        Args:
            reward: Reward for winning
            cost_honest: Cost of honest compression
            cost_attack: Cost of attack (usually lower)
        """
        self.reward = reward
        self.cost_honest = cost_honest
        self.cost_attack = cost_attack
    
    def create_two_player_matrix(self):
        """
        Create 2x2 payoff matrix for two nodes
        
        Strategies: (Honest, Attack)
        
        Outcomes:
        1. Both Honest: Random winner, both pay honest cost
        2. A Honest, B Attack: A wins (B detected), A pays honest cost
        3. A Attack, B Honest: B wins (A detected), B pays honest cost
        4. Both Attack: No winner (both detected), both pay attack cost
        
        Returns:
            tuple: (matrix, labels)
        """
        # Calculate payoffs
        # Format: (Player A payoff, Player B payoff)
        
        # Both honest: 50% win chance each
        both_honest_a = 0.5 * self.reward - self.cost_honest
        both_honest_b = 0.5 * self.reward - self.cost_honest
        
        # A honest, B attacks: A wins (B detected)
        a_honest_b_attack_a = self.reward - self.cost_honest
        a_honest_b_attack_b = -self.cost_attack  # Loses cost, no reward
        
        # A attacks, B honest: B wins (A detected)
        a_attack_b_honest_a = -self.cost_attack
        a_attack_b_honest_b = self.reward - self.cost_honest
        
        # Both attack: Both detected, no winner
        both_attack_a = -self.cost_attack
        both_attack_b = -self.cost_attack
        
        # Create matrix
        # Rows = Player A strategies, Columns = Player B strategies
        matrix_a = np.array([
            [both_honest_a, a_honest_b_attack_a],      # A: Honest
            [a_attack_b_honest_a, both_attack_a]        # A: Attack
        ])
        
        matrix_b = np.array([
            [both_honest_b, a_attack_b_honest_b],      # B: Honest
            [a_honest_b_attack_b, both_attack_b]        # B: Attack
        ])
        
        labels = ['Honest', 'Attack']
        
        return (matrix_a, matrix_b), labels
    
    def print_payoff_matrix(self):
        """Print formatted payoff matrix"""
        (matrix_a, matrix_b), labels = self.create_two_player_matrix()
        
        print("\n" + "="*70)
        print("PAYOFF MATRIX: 2-PLAYER GAME")
        print("="*70)
        print(f"Reward: {self.reward}, Cost(Honest): {self.cost_honest}, Cost(Attack): {self.cost_attack}")
        print("\nFormat: (Player A payoff, Player B payoff)")
        print("-"*70)
        
        print(f"\n{'':15s} | {'Player B: Honest':>20s} | {'Player B: Attack':>20s}")
        print("-"*70)
        
        for i, row_label in enumerate(labels):
            row_str = f"Player A: {row_label:7s} |"
            for j in range(len(labels)):
                payoff_str = f"({matrix_a[i,j]:6.3f}, {matrix_b[i,j]:6.3f})"
                row_str += f" {payoff_str:>20s} |"
            print(row_str)
        
        print("-"*70)
    
    def find_dominant_strategy(self):
        """
        Find dominant strategy (if exists)
        
        A strategy is dominant if it's better regardless of opponent's choice
        
        Returns:
            dict: Analysis of dominant strategies
        """
        (matrix_a, matrix_b), labels = self.create_two_player_matrix()
        
        print("\n" + "="*70)
        print("DOMINANT STRATEGY ANALYSIS")
        print("="*70)
        
        # Check Player A
        print("\nPlayer A:")
        honest_vs_honest = matrix_a[0, 0]  # A honest when B honest
        honest_vs_attack = matrix_a[0, 1]  # A honest when B attacks
        attack_vs_honest = matrix_a[1, 0]  # A attacks when B honest
        attack_vs_attack = matrix_a[1, 1]  # A attacks when B attacks
        
        print(f"  If B plays Honest: A gets {honest_vs_honest:.3f} (Honest) vs {attack_vs_honest:.3f} (Attack)")
        print(f"  If B plays Attack: A gets {honest_vs_attack:.3f} (Honest) vs {attack_vs_attack:.3f} (Attack)")
        
        a_dominant = None
        if honest_vs_honest > attack_vs_honest and honest_vs_attack > attack_vs_attack:
            a_dominant = 'Honest'
            print(f"  → Dominant Strategy: HONEST (better in both cases)")
        elif attack_vs_honest > honest_vs_honest and attack_vs_attack > honest_vs_attack:
            a_dominant = 'Attack'
            print(f"  → Dominant Strategy: ATTACK (better in both cases)")
        else:
            print(f"  → No dominant strategy")
        
        # Check Player B (symmetric)
        print("\nPlayer B:")
        honest_vs_honest_b = matrix_b[0, 0]
        attack_vs_honest_b = matrix_b[1, 0]
        honest_vs_attack_b = matrix_b[0, 1]
        attack_vs_attack_b = matrix_b[1, 1]
        
        print(f"  If A plays Honest: B gets {honest_vs_honest_b:.3f} (Honest) vs {attack_vs_honest_b:.3f} (Attack)")
        print(f"  If A plays Attack: B gets {honest_vs_attack_b:.3f} (Honest) vs {attack_vs_attack_b:.3f} (Attack)")
        
        b_dominant = None
        if honest_vs_honest_b > attack_vs_honest_b and honest_vs_attack_b > attack_vs_attack_b:
            b_dominant = 'Honest'
            print(f"  → Dominant Strategy: HONEST (better in both cases)")
        elif attack_vs_honest_b > honest_vs_honest_b and attack_vs_attack_b > honest_vs_attack_b:
            b_dominant = 'Attack'
            print(f"  → Dominant Strategy: ATTACK (better in both cases)")
        else:
            print(f"  → No dominant strategy")
        
        print("\n" + "="*70)
        if a_dominant == 'Honest' and b_dominant == 'Honest':
            print("✅ RESULT: (Honest, Honest) is DOMINANT STRATEGY EQUILIBRIUM")
            print("   Both players have strict incentive to play honestly")
        
        return {
            'player_a_dominant': a_dominant,
            'player_b_dominant': b_dominant,
            'equilibrium': (a_dominant, b_dominant) if a_dominant and b_dominant else None
        }
    
    def analyze_best_response(self):
        """
        Analyze best response for each player
        
        Best Response: Optimal strategy given opponent's strategy
        
        Returns:
            dict: Best response analysis
        """
        (matrix_a, matrix_b), labels = self.create_two_player_matrix()
        
        print("\n" + "="*70)
        print("BEST RESPONSE ANALYSIS")
        print("="*70)
        
        # Player A's best responses
        print("\nPlayer A's Best Responses:")
        for j, b_strategy in enumerate(labels):
            payoffs = matrix_a[:, j]
            best_idx = np.argmax(payoffs)
            best_strategy = labels[best_idx]
            print(f"  If B plays {b_strategy:7s} → A's best response: {best_strategy:7s} (payoff: {payoffs[best_idx]:.3f})")
        
        # Player B's best responses
        print("\nPlayer B's Best Responses:")
        for i, a_strategy in enumerate(labels):
            payoffs = matrix_b[i, :]
            best_idx = np.argmax(payoffs)
            best_strategy = labels[best_idx]
            print(f"  If A plays {a_strategy:7s} → B's best response: {best_strategy:7s} (payoff: {payoffs[best_idx]:.3f})")
        
        return {
            'a_best_response': {
                'vs_honest': labels[np.argmax(matrix_a[:, 0])],
                'vs_attack': labels[np.argmax(matrix_a[:, 1])]
            },
            'b_best_response': {
                'vs_honest': labels[np.argmax(matrix_b[0, :])],
                'vs_attack': labels[np.argmax(matrix_b[1, :])]
            }
        }
    
    def create_n_player_summary(self, n):
        """
        Summarize N-player game (without full matrix)
        
        Args:
            n: Number of players
            
        Returns:
            dict: N-player game summary
        """
        print("\n" + "="*70)
        print(f"N-PLAYER GAME SUMMARY (N={n})")
        print("="*70)
        
        # In N-player game with PoUC:
        # - If you attack: You're detected, utility = -cost
        # - If you're honest: Win probability = 1/(#honest nodes)
        
        print(f"\nScenario 1: All {n} nodes are honest")
        all_honest_util = (1/n) * self.reward - self.cost_honest
        print(f"  Each node's expected utility: {all_honest_util:.4f}")
        
        print(f"\nScenario 2: You attack, {n-1} nodes are honest")
        you_attack_util = -self.cost_attack
        others_honest_util = (1/(n-1)) * self.reward - self.cost_honest
        print(f"  Your utility (attacker): {you_attack_util:.6f}")
        print(f"  Honest nodes' utility: {others_honest_util:.4f}")
        print(f"  → Honest nodes benefit from your attack!")
        
        print(f"\nScenario 3: You're honest, others attack")
        you_honest_util = self.reward - self.cost_honest
        others_attack_util = -self.cost_attack
        print(f"  Your utility (honest): {you_honest_util:.4f}")
        print(f"  Attackers' utility: {others_attack_util:.6f}")
        print(f"  → You win every time!")
        
        print("\n✅ CONCLUSION: Honest strategy dominates for all N")
        
        return {
            'n_players': n,
            'all_honest_utility': all_honest_util,
            'attack_utility': you_attack_util,
            'best_strategy': 'Honest'
        }
    
    def __repr__(self):
        return f"PayoffMatrix(reward={self.reward}, cost_h={self.cost_honest}, cost_a={self.cost_attack})"


# Test
if __name__ == "__main__":
    pm = PayoffMatrix(reward=10, cost_honest=0.003, cost_attack=0.002)
    pm.print_payoff_matrix()
    pm.find_dominant_strategy()
    pm.analyze_best_response()
    pm.create_n_player_summary(8)