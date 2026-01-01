"""
core/network.py - Network Simulation with Consensus
Save as: core/network.py
"""

import time

class Network:
    def __init__(self, nodes, blockchain, validator):
        """
        Initialize the network
        
        Args:
            nodes: List of Node objects
            blockchain: Blockchain object
            validator: ByzantineAttackDetector object
        """
        self.nodes = nodes
        self.blockchain = blockchain
        self.validator = validator
        self.round_number = 0
        self.round_statistics = []
    
    def run_consensus_round(self, data):
        """
        Run one consensus round
        
        Args:
            data: Data to be compressed
            
        Returns:
            dict: Round statistics
        """
        self.round_number += 1
        round_start = time.time()
        
        print(f"\n{'='*70}")
        print(f"🔄 CONSENSUS ROUND {self.round_number}")
        print(f"{'='*70}")
        print(f"📦 Data size: {len(data):,} bytes")
        
        # Step 1: Broadcast to all nodes
        submissions = []
        print(f"\n⚙️  Nodes competing...")
        
        for node in self.nodes:
            submission = node.compress_data(data)
            if submission:
                submissions.append(submission)
                status = "🔴 MALICIOUS" if node.is_malicious else "✅"
                print(f"   {status} {node.node_id:20s} | "
                      f"Algo: {submission['algorithm']:5s} | "
                      f"Ratio: {submission['compression_ratio']:6.2f}x | "
                      f"Energy: {submission['energy_used']:.6f}s")
        import random
        import time as time_module
        
        # Base network delay
        base_delay = random.uniform(0.5, 1.5)
        
        # Add congestion spikes (10% chance of 3x delay)
        if random.random() < 0.1:
            base_delay *= 3.0
            print("   ⚠️ Network congestion detected")
        
        # Add random jitter
        jitter = random.gauss(0, 0.2)  # Gaussian noise
        network_delay = max(0.1, base_delay + jitter)
        
        time_module.sleep(network_delay)
        # END OF ADDITION
        # Step 2: Validate all submissions WITH REPUTATION
        print(f"\n🔍 Validating {len(submissions)} submissions...")
        valid_submissions = []
        detection_times = []  # Track how long detection takes
        
        for submission in submissions:
            # Get node reputation
            node = None
            for n in self.nodes:
                if n.node_id == submission['node_id']:
                    node = n
                    break
            
            reputation = node.reputation if node else 1.0
            
            # Validation takes variable time (1-8 blocks for detection)
            import random
            detection_delay = random.uniform(0.1, 0.8)
            import time as time_module
            time_module.sleep(detection_delay)
            detection_times.append(detection_delay)
            
            is_valid, attack_detected, attack_type, confidence = self.validator.validate_submission(
                submission, data, reputation
            )
            
            if is_valid:
                valid_submissions.append(submission)
                print(f"   ✅ {submission['node_id']:20s} - Valid (confidence: {confidence:.2f})")
                if node:
                    node.record_success()
                    # Increase reputation for honest behavior
                    node.reputation = min(1.0, node.reputation + 0.01)
            else:
                print(f"   ❌ {submission['node_id']:20s} - REJECTED ({attack_type}, confidence: {confidence:.2f})")
                if node:
                    node.record_detection()
                    # Reputation already decreased in _apply_attack
        
        # Step 3: Select winner
        if not valid_submissions:
            print("\n⚠️  No valid submissions! Round failed.")
            round_time = time.time() - round_start
            
            stats = {
                'round': self.round_number,
                'data_size': len(data),
                'submissions': len(submissions),
                'valid_submissions': 0,
                'winner': None,
                'winning_ratio': 0,
                'winning_energy': 0,
                'attacks_detected': len(submissions) - len(valid_submissions),
                'round_time': round_time
            }
            self.round_statistics.append(stats)
            return stats
        
        
        # Winner = best compression ratio, energy as tiebreaker
        winner = max(valid_submissions, 
                    key=lambda x: (x['compression_ratio'], -x['energy_used']))
        
        print(f"\n🏆 WINNER: {winner['node_id']}")
        print(f"   Compression: {winner['compression_ratio']:.2f}x")
        print(f"   Energy: {winner['energy_used']:.6f}s")
        print(f"   Algorithm: {winner['algorithm']}")
        
        # Step 4: Add block and distribute reward
        block = self.blockchain.add_block(winner, data)
        
        # Give reward to winner
        for node in self.nodes:
            if node.node_id == winner['node_id']:
                node.receive_reward(self.blockchain.reward_per_block)
                break
        
        round_time = time.time() - round_start
        print(f"\n⏱️  Round completed in {round_time:.4f} seconds")
        
        # Record statistics
        stats = {
            'round': self.round_number,
            'data_size': len(data),
            'submissions': len(submissions),
            'valid_submissions': len(valid_submissions),
            'winner': winner['node_id'],
            'winning_ratio': winner['compression_ratio'],
            'winning_energy': winner['energy_used'],
            'winning_algorithm': winner['algorithm'],
            'attacks_detected': len(submissions) - len(valid_submissions),
            'round_time': round_time,
            'block_index': block.index
        }
        self.round_statistics.append(stats)
        
        return stats
    
    def get_network_statistics(self):
        """Get comprehensive network statistics"""
        if not self.round_statistics:
            return {}
        
        total_rounds = len(self.round_statistics)
        successful_rounds = sum(1 for r in self.round_statistics if r['winner'] is not None)
        
        avg_ratio = sum(r['winning_ratio'] for r in self.round_statistics if r['winner']) / successful_rounds if successful_rounds > 0 else 0
        avg_energy = sum(r['winning_energy'] for r in self.round_statistics if r['winner']) / successful_rounds if successful_rounds > 0 else 0
        avg_time = sum(r['round_time'] for r in self.round_statistics) / total_rounds
        
        total_attacks = sum(r['attacks_detected'] for r in self.round_statistics)
        
        return {
            'total_rounds': total_rounds,
            'successful_rounds': successful_rounds,
            'failed_rounds': total_rounds - successful_rounds,
            'avg_compression_ratio': avg_ratio,
            'avg_energy_per_round': avg_energy,
            'avg_round_time': avg_time,
            'total_attacks_detected': total_attacks,
            'attack_detection_rate': (total_attacks / (total_rounds * len(self.nodes)) * 100) if total_rounds > 0 else 0
        }
    
    def print_summary(self):
        """Print simulation summary"""
        print(f"\n{'='*70}")
        print(f"📊 NETWORK SUMMARY")
        print(f"{'='*70}")
        
        net_stats = self.get_network_statistics()
        blockchain_stats = self.blockchain.get_statistics()
        
        print(f"\n🔗 Blockchain Statistics:")
        print(f"   Total blocks: {blockchain_stats['total_blocks']}")
        print(f"   Storage saved: {blockchain_stats['total_storage_saved']:,} bytes "
              f"({blockchain_stats['total_storage_saved']/1024:.2f} KB)")
        print(f"   Avg compression: {blockchain_stats['avg_compression_ratio']:.2f}x")
        print(f"   Total energy: {blockchain_stats['total_energy_consumed']:.6f}s")
        print(f"   Rewards distributed: {blockchain_stats['total_rewards_distributed']} tokens")
        
        print(f"\n🌐 Network Performance:")
        print(f"   Successful rounds: {net_stats['successful_rounds']}/{net_stats['total_rounds']}")
        print(f"   Avg round time: {net_stats['avg_round_time']:.4f}s")
        print(f"   Attacks detected: {net_stats['total_attacks_detected']}")
        
        print(f"\n🏆 Node Performance:")
        sorted_nodes = sorted(self.nodes, key=lambda n: n.blocks_won, reverse=True)
        for node in sorted_nodes:
            stats = node.get_statistics()
            status = "🔴 MALICIOUS" if node.is_malicious else "✅ HONEST   "
            print(f"   {status} {node.node_id:20s} | "
                  f"Wins: {stats['blocks_won']:3d} | "
                  f"Rewards: {stats['total_rewards']:5d} | "
                  f"Energy: {stats['total_energy']:.6f}s")
            if node.is_malicious:
                print(f"      └─ Attack: {node.attack_type}, "
                      f"Attempted: {stats['attacks_attempted']}, "
                      f"Detected: {stats['attacks_detected']} "
                      f"({stats['detection_rate']:.1f}%)")
        
        # Attack report
        attack_report = self.validator.get_detection_report()
        print(f"\n🛡️  Security Analysis:")
        print(f"   Total attacks detected: {attack_report['total_attacks_detected']}")
        if attack_report['total_attacks_detected'] > 0:
            print(f"   Attacks by type:")
            for attack_type, count in attack_report['by_type'].items():
                if count > 0:
                    print(f"      - {attack_type:25s}: {count:3d} "
                          f"({attack_report['detection_rate_by_type'][attack_type]:.1f}%)")
    
    def __repr__(self):
        return f"Network(nodes={len(self.nodes)}, rounds={self.round_number})"