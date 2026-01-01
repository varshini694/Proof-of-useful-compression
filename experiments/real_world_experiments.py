"""
experiments/real_world_experiments.py - Real-World Data Tests
Save as: experiments/real_world_experiments.py

Tests PoUC on real-world data types
"""

from core import Node, Blockchain, Network
from security import ByzantineAttackDetector
from data import RealWorldDataManager

class RealWorldExperiments:
    """
    Experiments on real-world data
    
    Tests:
    1. IoT sensor data
    2. Healthcare records
    3. Financial transaction data
    """
    
    def __init__(self):
        """Initialize real-world experiments"""
        self.results = {}
        self.data_manager = RealWorldDataManager()
    
    def test_real_world_data(self, num_rounds=20):
        """
        Test all three real-world data types
        
        Returns:
            dict: Results for each data type
        """
        print("\n" + "="*70)
        print("EXPERIMENT 6: REAL-WORLD DATA EVALUATION")
        print("="*70)
        print("Testing PoUC on IoT, Healthcare, and Financial data\n")
        
        data_types = ['iot', 'healthcare', 'financial']
        results = {}
        
        for data_type in data_types:
            print(f"\n--- {data_type.upper()} Data ---")
            
            blockchain = Blockchain()
            validator = ByzantineAttackDetector()
            
            nodes = [
                Node('Node-1', 'zlib', 6, None, False),
                Node('Node-2', 'zlib', 9, None, False),
                Node('Node-3', 'bz2', 6, None, False),
                Node('Node-4', 'bz2', 9, None, False),
                Node('Node-5', 'lzma', 6, None, False),
                Node('Node-6', 'lzma', 9, None, False),
            ]
            
            network = Network(nodes, blockchain, validator)
            
            compression_ratios = []
            storage_saved_list = []
            energy_used_list = []
            
            for i in range(num_rounds):
                # Load real-world data
                data = self.data_manager.load_dataset(data_type, 100)
                stats = network.run_consensus_round(data)
                
                if stats['winner']:
                    compression_ratios.append(stats['winning_ratio'])
                    energy_used_list.append(stats['winning_energy'])
            
            # Calculate statistics
            avg_ratio = sum(compression_ratios) / len(compression_ratios) if compression_ratios else 0
            min_ratio = min(compression_ratios) if compression_ratios else 0
            max_ratio = max(compression_ratios) if compression_ratios else 0
            avg_energy = sum(energy_used_list) / len(energy_used_list) if energy_used_list else 0
            
            blockchain_stats = blockchain.get_statistics()
            
            results[data_type] = {
                'data_type': data_type,
                'num_rounds': num_rounds,
                'avg_compression_ratio': avg_ratio,
                'min_compression_ratio': min_ratio,
                'max_compression_ratio': max_ratio,
                'total_storage_saved': blockchain_stats['total_storage_saved'],
                'avg_storage_saved': blockchain_stats['avg_storage_saved_per_block'],
                'avg_energy': avg_energy
            }
            
            print(f"  Avg compression: {avg_ratio:.2f}x")
            print(f"  Range: {min_ratio:.2f}x - {max_ratio:.2f}x")
            print(f"  Storage saved: {blockchain_stats['total_storage_saved']:,} bytes")
            print(f"  Avg energy: {avg_energy:.6f}s")
        
        # Summary
        print("\n" + "="*70)
        print("REAL-WORLD DATA SUMMARY")
        print("="*70)
        print(f"{'Data Type':12s} | {'Avg Compression':15s} | {'Storage Saved':14s}")
        print("-"*70)
        
        for data_type, stats in results.items():
            print(f"{data_type:12s} | {stats['avg_compression_ratio']:14.2f}x | "
                  f"{stats['total_storage_saved']:13,} bytes")
        
        self.results['real_world_data'] = results
        return results
    
    def run_all_realworld_experiments(self):
        """Run all real-world data experiments"""
        print("\n" + "#"*70)
        print("RUNNING REAL-WORLD DATA EXPERIMENTS")
        print("#"*70)
        
        self.test_real_world_data(20)
        
        print("\n" + "#"*70)
        print("REAL-WORLD EXPERIMENTS COMPLETE")
        print("#"*70)
        
        return self.results