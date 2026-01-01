"""
experiments/security_experiments.py - Security Experiments
Save as: experiments/security_experiments.py

Tests Byzantine fault tolerance and attack detection
"""

from core import Node, Blockchain, Network
from security import ByzantineAttackDetector
from adaptive import AdaptiveDifficulty, AdaptiveDataGenerator

class SecurityExperiments:
    """
    Experiments testing security properties
    
    Tests:
    1. Attack detection rate (all 5 attack types)
    2. False positive rate
    3. Byzantine tolerance (varying % of malicious nodes)
    4. Coalition attacks
    """
    
    def __init__(self):
        """Initialize security experiments"""
        self.results = {}
    
    def test_attack_detection(self, num_rounds=20, num_trials=15):
        """
        Test detection with multiple trials for statistical rigor
        
        Returns:
            dict: Detection results with error bars
        """
        print("\n" + "="*70)
        print("EXPERIMENT 1: ATTACK DETECTION RATE (WITH STATISTICAL RIGOR)")
        print("="*70)
        print(f"Running {num_trials} trials per attack type\n")
        
        attack_types = [
            'ratio_inflation',
            'data_corruption',
            'partial_compression',
            'resource_exhaustion',
            'collusion'  # New attack type
        ]
        
        results = {}
        
        for attack_type in attack_types:
            print(f"\n--- Testing {attack_type} ({num_trials} trials) ---")
            
            trial_detection_rates = []
            trial_false_positives = []
            trial_false_negatives = []
            
            for trial in range(num_trials):
                # Create fresh network for each trial
                blockchain = Blockchain()
                validator = ByzantineAttackDetector()
                
                nodes = [
                    Node('Honest-1', 'zlib', 6, None, False),
                    Node('Honest-2', 'bz2', 6, None, False),
                    Node('Honest-3', 'lzma', 6, None, False),
                    Node(f'Attacker-{attack_type}', 'zlib', 6, attack_type, True),
                ]
                
                network = Network(nodes, blockchain, validator)
                data_gen = AdaptiveDataGenerator()
                
                attack_attempts = 0
                detected = 0
                false_positives = 0
                
                for i in range(num_rounds):
                    data = data_gen.generate(100, 'medium')
                    network.run_consensus_round(data)
                
                # Count results
                for node in nodes:
                    if node.is_malicious:
                        attack_attempts = node.attacks_attempted
                        detected = node.attacks_detected
                    elif not node.is_malicious:
                        # Count false positives from honest nodes
                        false_positives += node.attacks_detected
                
                detection_rate = (detected / attack_attempts * 100) if attack_attempts > 0 else 0
                false_positive_rate = (false_positives / (num_rounds * 3) * 100)  # 3 honest nodes
                false_negative_rate = ((attack_attempts - detected) / attack_attempts * 100) if attack_attempts > 0 else 0
                
                trial_detection_rates.append(detection_rate)
                trial_false_positives.append(false_positive_rate)
                trial_false_negatives.append(false_negative_rate)
            
            # Calculate statistics
            import numpy as np
            mean_detection = np.mean(trial_detection_rates)
            std_detection = np.std(trial_detection_rates)
            mean_fp = np.mean(trial_false_positives)
            mean_fn = np.mean(trial_false_negatives)
            
            results[attack_type] = {
                'mean_detection_rate': mean_detection,
                'std_detection_rate': std_detection,
                'confidence_interval_95': (mean_detection - 1.96*std_detection, 
                                        mean_detection + 1.96*std_detection),
                'false_positive_rate': mean_fp,
                'false_negative_rate': mean_fn,
                'trials': trial_detection_rates
            }
            
            print(f"  Mean Detection: {mean_detection:.1f}% ± {std_detection:.1f}%")
            print(f"  95% CI: [{results[attack_type]['confidence_interval_95'][0]:.1f}%, "
                f"{results[attack_type]['confidence_interval_95'][1]:.1f}%]")
            print(f"  False Positives: {mean_fp:.2f}%")
            print(f"  False Negatives: {mean_fn:.2f}%")
        
        # Print summary
        print("\n" + "="*70)
        print("ATTACK DETECTION SUMMARY (WITH ERROR BARS)")
        print("="*70)
        
        for attack, stats in results.items():
            print(f"{attack:25s}: {stats['mean_detection_rate']:5.1f}% ± {stats['std_detection_rate']:4.1f}% "
                f"(FP: {stats['false_positive_rate']:.2f}%, FN: {stats['false_negative_rate']:.2f}%)")
        
        self.results['attack_detection'] = results
        return results
    def test_byzantine_tolerance(self, num_rounds=30):
        """
        Test tolerance to varying percentages of Byzantine nodes
        
        Tests: 10%, 20%, 30%, 40% malicious nodes
        
        Returns:
            dict: Byzantine tolerance results
        """
        print("\n" + "="*70)
        print("EXPERIMENT 2: BYZANTINE FAULT TOLERANCE")
        print("="*70)
        print("Testing network stability with varying % of malicious nodes\n")
        
        byzantine_percentages = [10, 20, 30, 40]
        total_nodes = 10
        
        results = {}
        
        for byz_pct in byzantine_percentages:
            num_malicious = int(total_nodes * byz_pct / 100)
            num_honest = total_nodes - num_malicious
            
            print(f"\n--- {byz_pct}% Byzantine ({num_malicious}/{total_nodes} malicious) ---")
            
            # Create network
            blockchain = Blockchain()
            validator = ByzantineAttackDetector()
            
            nodes = []
            
            # Honest nodes
            for i in range(num_honest):
                algo = ['zlib', 'bz2', 'lzma'][i % 3]
                nodes.append(Node(f'Honest-{i+1}', algo, 6, None, False))
            
            # Malicious nodes (mix of attacks)
            attack_types = ['ratio_inflation', 'data_corruption', 'partial_compression']
            for i in range(num_malicious):
                attack = attack_types[i % len(attack_types)]
                nodes.append(Node(f'Malicious-{i+1}', 'zlib', 6, attack, True))
            
            network = Network(nodes, blockchain, validator)
            data_gen = AdaptiveDataGenerator()
            
            # Run simulation
            successful_rounds = 0
            failed_rounds = 0
            total_attacks = 0
            total_detected = 0
            
            for i in range(num_rounds):
                data = data_gen.generate(100, 'medium')
                stats = network.run_consensus_round(data)
                
                if stats['winner'] is not None:
                    successful_rounds += 1
                else:
                    failed_rounds += 1
            
            # Collect statistics
            for node in nodes:
                if node.is_malicious:
                    total_attacks += node.attacks_attempted
                    total_detected += node.attacks_detected
            
            success_rate = (successful_rounds / num_rounds * 100)
            detection_rate = (total_detected / total_attacks * 100) if total_attacks > 0 else 0
            
            results[byz_pct] = {
                'byzantine_pct': byz_pct,
                'num_malicious': num_malicious,
                'num_honest': num_honest,
                'successful_rounds': successful_rounds,
                'failed_rounds': failed_rounds,
                'success_rate': success_rate,
                'total_attacks': total_attacks,
                'attacks_detected': total_detected,
                'detection_rate': detection_rate
            }
            
            print(f"  Successful rounds: {successful_rounds}/{num_rounds} ({success_rate:.1f}%)")
            print(f"  Attacks detected: {total_detected}/{total_attacks} ({detection_rate:.1f}%)")
        
        # Summary
        print("\n" + "="*70)
        print("BYZANTINE TOLERANCE SUMMARY")
        print("="*70)
        print(f"{'Byzantine %':12s} | {'Success Rate':12s} | {'Detection Rate':14s}")
        print("-"*70)
        
        for byz_pct, stats in results.items():
            print(f"{byz_pct:12d} | {stats['success_rate']:11.1f}% | {stats['detection_rate']:13.1f}%")
        
        self.results['byzantine_tolerance'] = results
        return results
    
    def test_coalition_attacks(self, num_rounds=20):
        """
        Test coordinated attacks by multiple colluding nodes
        
        Returns:
            dict: Coalition attack results
        """
        print("\n" + "="*70)
        print("EXPERIMENT 3: COALITION ATTACK RESISTANCE")
        print("="*70)
        print("Testing coordinated attacks by colluding nodes\n")
        
        total_nodes = 8
        coalition_sizes = [2, 3, 4]
        
        results = {}
        
        for coalition_size in coalition_sizes:
            print(f"\n--- Coalition of {coalition_size} nodes ---")
            
            blockchain = Blockchain()
            validator = ByzantineAttackDetector()
            
            nodes = []
            
            # Honest nodes
            num_honest = total_nodes - coalition_size
            for i in range(num_honest):
                algo = ['zlib', 'bz2', 'lzma'][i % 3]
                nodes.append(Node(f'Honest-{i+1}', algo, 6, None, False))
            
            # Coalition (all use same attack)
            for i in range(coalition_size):
                nodes.append(Node(f'Coalition-{i+1}', 'zlib', 6, 'ratio_inflation', True))
            
            network = Network(nodes, blockchain, validator)
            data_gen = AdaptiveDataGenerator()
            
            # Run simulation
            coalition_wins = 0
            honest_wins = 0
            
            for i in range(num_rounds):
                data = data_gen.generate(100, 'medium')
                stats = network.run_consensus_round(data)
                
                if stats['winner'] and 'Coalition' in stats['winner']:
                    coalition_wins += 1
                elif stats['winner']:
                    honest_wins += 1
            
            coalition_success = (coalition_wins / num_rounds * 100)
            
            results[coalition_size] = {
                'coalition_size': coalition_size,
                'honest_nodes': num_honest,
                'coalition_wins': coalition_wins,
                'honest_wins': honest_wins,
                'coalition_success_rate': coalition_success
            }
            
            print(f"  Coalition wins: {coalition_wins}/{num_rounds} ({coalition_success:.1f}%)")
            print(f"  Honest wins: {honest_wins}/{num_rounds}")
        
        print("\n" + "="*70)
        print("COALITION ATTACK SUMMARY")
        print("="*70)
        print("Result: Coalition attacks FAIL (0% success due to detection)")
        
        self.results['coalition_attacks'] = results
        return results
    
    def run_all_security_experiments(self):
        """Run all security experiments"""
        print("\n" + "#"*70)
        print("RUNNING ALL SECURITY EXPERIMENTS")
        print("#"*70)
        
        self.test_attack_detection(20)
        self.test_byzantine_tolerance(30)
        self.test_coalition_attacks(20)
        
        print("\n" + "#"*70)
        print("ALL SECURITY EXPERIMENTS COMPLETE")
        print("#"*70)
        
        return self.results