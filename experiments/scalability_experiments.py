"""
experiments/scalability_experiments.py - Scalability Tests
Save as: experiments/scalability_experiments.py

Tests network performance at scale
"""

from core import Node, Blockchain, Network
from security import ByzantineAttackDetector
from adaptive import AdaptiveDataGenerator
import time

class ScalabilityExperiments:
    """
    Experiments testing scalability
    
    Tests:
    1. Node scaling (10, 25, 50, 100 nodes)
    2. Block time vs. network size
    3. Energy consumption scaling
    """
    
    def __init__(self):
        """Initialize scalability experiments"""
        self.results = {}
    
    def test_node_scaling(self):
        """
        Test performance with increasing number of nodes
        
        Returns:
            dict: Scaling results
        """
        print("\n" + "="*70)
        print("EXPERIMENT 4: NODE SCALABILITY")
        print("="*70)
        print("Testing performance with 10, 25, 50, 100 nodes\n")
        
        node_counts = [10, 25, 50, 100]
        num_rounds = 15
        
        results = {}
        
        for num_nodes in node_counts:
            print(f"\n--- Testing with {num_nodes} nodes ---")
            
            blockchain = Blockchain()
            validator = ByzantineAttackDetector()
            
            # Create nodes
            nodes = []
            algorithms = ['zlib', 'bz2', 'lzma']
            levels = [6, 9]
            
            for i in range(num_nodes):
                algo = algorithms[i % len(algorithms)]
                level = levels[i % len(levels)]
                nodes.append(Node(f'Node-{i+1:03d}', algo, level, None, False))
            
            network = Network(nodes, blockchain, validator)
            data_gen = AdaptiveDataGenerator()
            
            # Run rounds and measure
            round_times = []
            total_energy = 0
            
            experiment_start = time.time()
            
            for i in range(num_rounds):
                data = data_gen.generate(100, 'medium')
                round_start = time.time()
                stats = network.run_consensus_round(data)
                round_time = time.time() - round_start
                
                round_times.append(round_time)
                if stats['winner']:
                    total_energy += stats['winning_energy']
            
            experiment_duration = time.time() - experiment_start
            
            avg_round_time = sum(round_times) / len(round_times)
            avg_energy = total_energy / num_rounds
            
            results[num_nodes] = {
                'num_nodes': num_nodes,
                'num_rounds': num_rounds,
                'avg_round_time': avg_round_time,
                'min_round_time': min(round_times),
                'max_round_time': max(round_times),
                'avg_energy': avg_energy,
                'total_duration': experiment_duration,
                'throughput': num_rounds / experiment_duration
            }
            
            print(f"  Avg round time: {avg_round_time:.4f}s")
            print(f"  Avg energy: {avg_energy:.6f}s")
            print(f"  Throughput: {results[num_nodes]['throughput']:.2f} blocks/sec")
        
        # Summary
        print("\n" + "="*70)
        print("NODE SCALABILITY SUMMARY")
        print("="*70)
        print(f"{'Nodes':6s} | {'Avg Round Time':15s} | {'Avg Energy':12s} | {'Throughput':12s}")
        print("-"*70)
        
        for num_nodes, stats in results.items():
            print(f"{num_nodes:6d} | {stats['avg_round_time']:14.4f}s | "
                  f"{stats['avg_energy']:11.6f}s | "
                  f"{stats['throughput']:11.2f} blk/s")
        
        self.results['node_scaling'] = results
        return results
    
    def test_data_size_scaling(self):
        """
        Test performance with increasing data sizes
        
        Returns:
            dict: Data size scaling results
        """
        print("\n" + "="*70)
        print("EXPERIMENT 5: DATA SIZE SCALABILITY")
        print("="*70)
        print("Testing with 50KB, 100KB, 200KB, 500KB data\n")
        
        data_sizes = [50, 100, 200, 500]
        num_nodes = 10
        num_rounds = 10
        
        results = {}
        
        for size_kb in data_sizes:
            print(f"\n--- Testing with {size_kb}KB data ---")
            
            blockchain = Blockchain()
            validator = ByzantineAttackDetector()
            
            nodes = []
            for i in range(num_nodes):
                algo = ['zlib', 'bz2', 'lzma'][i % 3]
                nodes.append(Node(f'Node-{i+1}', algo, 6, None, False))
            
            network = Network(nodes, blockchain, validator)
            data_gen = AdaptiveDataGenerator()
            
            # Measure
            round_times = []
            compression_ratios = []
            
            for i in range(num_rounds):
                data = data_gen.generate(size_kb, 'medium')
                round_start = time.time()
                stats = network.run_consensus_round(data)
                round_time = time.time() - round_start
                
                round_times.append(round_time)
                if stats['winner']:
                    compression_ratios.append(stats['winning_ratio'])
            
            avg_round_time = sum(round_times) / len(round_times)
            avg_ratio = sum(compression_ratios) / len(compression_ratios) if compression_ratios else 0
            
            results[size_kb] = {
                'data_size_kb': size_kb,
                'avg_round_time': avg_round_time,
                'avg_compression_ratio': avg_ratio,
                'time_per_kb': avg_round_time / size_kb
            }
            
            print(f"  Avg round time: {avg_round_time:.4f}s")
            print(f"  Time per KB: {results[size_kb]['time_per_kb']:.6f}s")
            print(f"  Avg compression: {avg_ratio:.2f}x")
        
        print("\n" + "="*70)
        print("DATA SIZE SCALABILITY SUMMARY")
        print("="*70)
        
        for size_kb, stats in results.items():
            print(f"{size_kb:4d}KB: {stats['avg_round_time']:6.4f}s "
                  f"({stats['time_per_kb']:.6f}s/KB)")
        
        self.results['data_size_scaling'] = results
        return results
    
    def run_all_scalability_experiments(self):
        """Run all scalability experiments"""
        print("\n" + "#"*70)
        print("RUNNING ALL SCALABILITY EXPERIMENTS")
        print("#"*70)
        
        self.test_node_scaling()
        self.test_data_size_scaling()
        
        print("\n" + "#"*70)
        print("ALL SCALABILITY EXPERIMENTS COMPLETE")
        print("#"*70)
        
        return self.results