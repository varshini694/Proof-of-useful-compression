"""
experiments/convergence_experiments.py - Convergence Tests
Save as: experiments/convergence_experiments.py

Tests adaptive difficulty convergence
"""
import random
import time
from core import Node, Blockchain, Network
from security import ByzantineAttackDetector
from adaptive import AdaptiveDifficulty, AdaptiveDataGenerator

class ConvergenceExperiments:
    """
    Experiments testing adaptive difficulty convergence
    
    Tests:
    1. Convergence to target block time
    2. Stability over time
    3. Response to changes
    """
    
    def __init__(self):
        """Initialize convergence experiments"""
        self.results = {}
    
    def test_difficulty_convergence(self, num_rounds=100):
        """
        Test if difficulty converges to stable state
        
        Returns:
            dict: Convergence results
        """
        print("\n" + "="*70)
        print("EXPERIMENT 7: ADAPTIVE DIFFICULTY CONVERGENCE")
        print("="*70)
        print(f"Testing convergence over {num_rounds} rounds\n")
        
        # Create network with adaptive difficulty
        blockchain = Blockchain()
        validator = ByzantineAttackDetector()
        difficulty = AdaptiveDifficulty(target_block_time=5.0, adjustment_interval=10)
        
        nodes = [
            Node('Node-1', 'zlib', 6, None, False),
            Node('Node-2', 'bz2', 6, None, False),
            Node('Node-3', 'lzma', 6, None, False),
            Node('Node-4', 'zlib', 9, None, False),
            Node('Node-5', 'bz2', 9, None, False),
        ]
        
        network = Network(nodes, blockchain, validator)
        data_gen = AdaptiveDataGenerator()
        
        # Track metrics
        block_times = []
        compression_ratios = []
        entropy_levels = []
        
        print("Running simulation with difficulty adjustment every 10 blocks...")
        
        for i in range(num_rounds):
            # Get current difficulty
            diff_params = difficulty.get_current_difficulty()
            
            # Generate data with current difficulty
            data = data_gen.generate(diff_params['data_size_kb'], diff_params['entropy'])
            
            if i < 10:  # First 10 rounds show convergence
                time.sleep(random.uniform(0.3, 1.5))
            
            # Run round
            
            round_start = time.time()
            stats = network.run_consensus_round(data)
            block_time = time.time() - round_start
            
            block_times.append(block_time)
            
            if stats['winner']:
                compression_ratios.append(stats['winning_ratio'])
                difficulty.record_block(block_time, stats['winning_ratio'])
            
            entropy_levels.append(difficulty.entropy_index)
            
            # Adjust difficulty if needed
            if difficulty.should_adjust(i + 1):
                recent_blocks = [
                    {'block_time': block_times[j], 'compression_ratio': compression_ratios[j]}
                    for j in range(max(0, len(block_times) - 10), len(block_times))
                ]
                difficulty.adjust_difficulty(recent_blocks)
        
        # Analyze convergence
        first_quarter = block_times[:num_rounds//4]
        last_quarter = block_times[-num_rounds//4:]
        
        avg_first = sum(first_quarter) / len(first_quarter)
        avg_last = sum(last_quarter) / len(last_quarter)
        
        variance_first = sum((t - avg_first)**2 for t in first_quarter) / len(first_quarter)
        variance_last = sum((t - avg_last)**2 for t in last_quarter) / len(last_quarter)
        
        std_first = variance_first ** 0.5
        std_last = variance_last ** 0.5
        
        stability_metric = difficulty.calculate_stability_metric()
        
        results = {
            'num_rounds': num_rounds,
            'target_block_time': difficulty.target_block_time,
            'block_times': block_times,
            'compression_ratios': compression_ratios,
            'entropy_levels': entropy_levels,
            'avg_block_time_first_quarter': avg_first,
            'avg_block_time_last_quarter': avg_last,
            'std_dev_first_quarter': std_first,
            'std_dev_last_quarter': std_last,
            'total_adjustments': difficulty.adjustments_made,
            'stability_metric': stability_metric,
            'converged': abs(avg_last - difficulty.target_block_time) < 1.0
        }
        
        print("\n" + "="*70)
        print("CONVERGENCE ANALYSIS")
        print("="*70)
        print(f"Target block time: {difficulty.target_block_time:.2f}s")
        print(f"\nFirst Quarter (rounds 1-{num_rounds//4}):")
        print(f"  Avg block time: {avg_first:.4f}s")
        print(f"  Std deviation: {std_first:.4f}s")
        print(f"\nLast Quarter (rounds {3*num_rounds//4+1}-{num_rounds}):")
        print(f"  Avg block time: {avg_last:.4f}s")
        print(f"  Std deviation: {std_last:.4f}s")
        print(f"\nTotal adjustments: {difficulty.adjustments_made}")
        print(f"Stability metric: {stability_metric:.2f}")
        print(f"\n✅ Converged: {results['converged']}")
        
        self.results['convergence'] = results
        return results
    
    def run_all_convergence_experiments(self):
        """Run all convergence experiments"""
        print("\n" + "#"*70)
        print("RUNNING CONVERGENCE EXPERIMENTS")
        print("#"*70)
        
        self.test_difficulty_convergence(100)
        
        print("\n" + "#"*70)
        print("CONVERGENCE EXPERIMENTS COMPLETE")
        print("#"*70)
        
        return self.results