"""
game_theory/incentive_analysis.py - Incentive Analysis
Save as: game_theory/incentive_analysis.py

This is CONTRIBUTION #4: Game-theoretic analysis (simplified for BTech)
Focus: Intuitive incentive analysis and basic payoff comparisons
"""

class IncentiveAnalyzer:
    """
    Analyzes incentives for honest vs. malicious behavior in PoUC
    
    Key Question: Is honest compression the rational strategy?
    
    Simplified Game Theory Approach:
    1. Define players (nodes)
    2. Define strategies (honest, various attacks)
    3. Calculate payoffs (rewards - costs)
    4. Compare: Is honest strategy dominant?
    """
    
    def __init__(self, reward_per_block=10, detection_penalty=0):
        """
        Initialize incentive analyzer
        
        Args:
            reward_per_block: Reward for winning a block
            detection_penalty: Penalty for detected attacks (currently 0)
        """
        self.reward_per_block = reward_per_block
        self.detection_penalty = detection_penalty
        
        # Cost models (simplified)
        self.compression_costs = {
            'zlib_low': 0.001,      # Fast, low compression
            'zlib_medium': 0.002,   # Moderate
            'zlib_high': 0.003,     # Slow, high compression
            'bz2_medium': 0.004,    # Slower
            'bz2_high': 0.006,      # Very slow
            'lzma_medium': 0.008,   # Much slower
            'lzma_high': 0.012      # Slowest, best compression
        }
        
        # Expected compression ratios
        self.expected_ratios = {
            'zlib_low': 1.5,
            'zlib_medium': 2.0,
            'zlib_high': 2.5,
            'bz2_medium': 2.8,
            'bz2_high': 3.2,
            'lzma_medium': 3.5,
            'lzma_high': 4.0
        }
    
    def calculate_honest_utility(self, strategy, num_competitors):
        """
        Calculate expected utility for honest compression
        
        Utility = (Probability of Winning × Reward) - Cost
        
        Args:
            strategy: Compression strategy (e.g., 'lzma_high')
            num_competitors: Number of competing nodes
            
        Returns:
            dict: Utility breakdown
        """
        cost = self.compression_costs.get(strategy, 0.005)
        expected_ratio = self.expected_ratios.get(strategy, 2.0)
        
        # Simplified probability: better compression = higher win chance
        # Assume win probability proportional to compression ratio
        total_ratios = sum(self.expected_ratios.values())
        win_probability = expected_ratio / (total_ratios / len(self.expected_ratios))
        win_probability = win_probability / num_competitors  # Adjust for competition
        win_probability = min(win_probability, 1.0)  # Cap at 100%
        
        expected_reward = win_probability * self.reward_per_block
        utility = expected_reward - cost
        
        return {
            'strategy': strategy,
            'cost': cost,
            'expected_ratio': expected_ratio,
            'win_probability': win_probability,
            'expected_reward': expected_reward,
            'utility': utility,
            'roi': (expected_reward / cost - 1) * 100 if cost > 0 else 0
        }
    
    def calculate_attack_utility(self, attack_type, base_strategy, num_competitors):
        """
        Calculate expected utility for malicious behavior
        
        Key Insight: Attacks are detected with 100% probability in PoUC
        Therefore: Attack utility = -cost (no reward)
        
        Args:
            attack_type: Type of attack
            base_strategy: Compression strategy attacker would use
            num_competitors: Number of competing nodes
            
        Returns:
            dict: Utility breakdown
        """
        # Cost is same as honest (attacker still compresses)
        cost = self.compression_costs.get(base_strategy, 0.005)
        
        # Attack is detected with 100% probability
        detection_probability = 1.0
        
        # If detected, no reward + potential penalty
        expected_reward = 0
        penalty = self.detection_penalty
        
        utility = expected_reward - cost - penalty
        
        return {
            'attack_type': attack_type,
            'base_strategy': base_strategy,
            'cost': cost,
            'detection_probability': detection_probability,
            'expected_reward': expected_reward,
            'penalty': penalty,
            'utility': utility,
            'success_probability': 0.0  # Never succeeds with detection
        }
    
    def compare_strategies(self, num_competitors=8):
        """
        Compare honest vs. attack strategies
        
        Returns:
            dict: Comparison results
        """
        print("\n" + "="*70)
        print("INCENTIVE ANALYSIS: HONEST vs. MALICIOUS STRATEGIES")
        print("="*70)
        print(f"Competitors: {num_competitors} nodes")
        print(f"Reward per block: {self.reward_per_block} tokens")
        print(f"Detection penalty: {self.detection_penalty} tokens")
        
        # Analyze honest strategies
        print("\n" + "-"*70)
        print("HONEST STRATEGIES:")
        print("-"*70)
        
        honest_utilities = []
        for strategy in ['zlib_medium', 'bz2_high', 'lzma_high']:
            result = self.calculate_honest_utility(strategy, num_competitors)
            honest_utilities.append(result)
            
            print(f"\n{strategy}:")
            print(f"  Cost: {result['cost']:.6f}s")
            print(f"  Expected ratio: {result['expected_ratio']:.2f}x")
            print(f"  Win probability: {result['win_probability']*100:.2f}%")
            print(f"  Expected reward: {result['expected_reward']:.4f} tokens")
            print(f"  Utility: {result['utility']:.4f} tokens")
            print(f"  ROI: {result['roi']:.1f}%")
        
        # Analyze attack strategies
        print("\n" + "-"*70)
        print("ATTACK STRATEGIES:")
        print("-"*70)
        
        attack_types = [
            'ratio_inflation',
            'data_corruption',
            'partial_compression',
            'algorithm_lying',
            'resource_exhaustion'
        ]
        
        attack_utilities = []
        for attack in attack_types:
            result = self.calculate_attack_utility(attack, 'zlib_medium', num_competitors)
            attack_utilities.append(result)
            
            print(f"\n{attack}:")
            print(f"  Cost: {result['cost']:.6f}s")
            print(f"  Detection probability: {result['detection_probability']*100:.0f}%")
            print(f"  Expected reward: {result['expected_reward']:.4f} tokens")
            print(f"  Utility: {result['utility']:.6f} tokens (NEGATIVE)")
            print(f"  Success probability: {result['success_probability']*100:.0f}%")
        
        # Conclusion
        print("\n" + "="*70)
        print("CONCLUSION:")
        print("="*70)
        
        best_honest = max(honest_utilities, key=lambda x: x['utility'])
        best_attack = max(attack_utilities, key=lambda x: x['utility'])
        
        print(f"\nBest honest strategy: {best_honest['strategy']}")
        print(f"  Utility: {best_honest['utility']:.4f} tokens")
        print(f"\nBest attack strategy: {best_attack['attack_type']}")
        print(f"  Utility: {best_attack['utility']:.6f} tokens")
        
        print(f"\n✅ RESULT: Honest strategy is STRICTLY DOMINANT")
        print(f"   Utility difference: {best_honest['utility'] - best_attack['utility']:.4f} tokens")
        print(f"   Rational nodes will always choose honest compression")
        
        return {
            'honest_strategies': honest_utilities,
            'attack_strategies': attack_utilities,
            'best_honest': best_honest,
            'best_attack': best_attack,
            'honest_is_dominant': best_honest['utility'] > best_attack['utility']
        }
    
    def analyze_coalition_attack(self, num_attackers, total_nodes):
        """
        Analyze if coalition attacks are profitable
        
        Coalition: Multiple nodes cooperating to attack
        
        Args:
            num_attackers: Number of colluding nodes
            total_nodes: Total network size
            
        Returns:
            dict: Coalition analysis
        """
        print("\n" + "="*70)
        print(f"COALITION ATTACK ANALYSIS: {num_attackers}/{total_nodes} nodes collude")
        print("="*70)
        
        # Even with coalition, attacks are detected
        # Detection is per-submission, not per-node
        
        honest_nodes = total_nodes - num_attackers
        
        # Each attacker still pays cost but gets no reward
        attacker_utility = -self.compression_costs['zlib_medium']  # Cost only
        coalition_utility = num_attackers * attacker_utility
        
        # Honest nodes share remaining rewards
        # More attackers = fewer competitors for honest nodes
        honest_win_prob = 1.0 / honest_nodes if honest_nodes > 0 else 0
        honest_utility = (honest_win_prob * self.reward_per_block - 
                         self.compression_costs['lzma_high'])
        
        print(f"\nAttacker utility (per node): {attacker_utility:.6f} tokens")
        print(f"Coalition total utility: {coalition_utility:.6f} tokens")
        print(f"Honest node utility: {honest_utility:.4f} tokens")
        
        print(f"\n✅ RESULT: Coalition attack is UNPROFITABLE")
        print(f"   Attackers lose: {abs(coalition_utility):.6f} tokens")
        print(f"   Honest nodes benefit from reduced competition")
        
        return {
            'num_attackers': num_attackers,
            'total_nodes': total_nodes,
            'attacker_utility': attacker_utility,
            'coalition_utility': coalition_utility,
            'honest_utility': honest_utility,
            'coalition_profitable': False
        }
    
    def get_formal_model(self):
        """
        Get formal game-theoretic model for paper
        
        Returns:
            dict: Formal model description
        """
        return {
            'game_type': 'Non-cooperative game with complete information',
            'players': 'N nodes competing to add blocks',
            'strategies': {
                'honest': 'Compress data optimally using valid algorithm',
                'attack': 'Any of 5 Byzantine attack strategies'
            },
            'payoff_function': '''
                Honest: U_h = P(win) × R - C(compression)
                Attack: U_a = P(win|attack) × R - C(compression) - Penalty
                
                Where:
                - P(win) = probability of winning consensus
                - R = reward per block
                - C = computational cost
                - P(win|attack) = 0 (due to 100% detection)
            ''',
            'nash_equilibrium': 'All nodes choosing honest compression',
            'proof_sketch': '''
                1. For any attack strategy: U_a < 0 (negative utility)
                2. For honest strategy: U_h > 0 (positive expected utility)
                3. Therefore: U_h > U_a for all attack types
                4. Conclusion: Honest is strictly dominant strategy
            ''',
            'assumptions': [
                'Rational players (profit-maximizing)',
                'Perfect detection of attacks',
                'Positive block rewards',
                'Non-zero computational costs'
            ]
        }
    
    def __repr__(self):
        return f"IncentiveAnalyzer(reward={self.reward_per_block}, penalty={self.detection_penalty})"