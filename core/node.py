"""
core/node.py - Enhanced Node with Attack Capabilities
Save as: core/node.py
"""

import zlib
import bz2
import lzma
import hashlib
import time
import psutil
import os
import random
import time as time_module

class Node:
    def __init__(self, node_id, compression_algorithm='zlib', compression_level=6, 
                 attack_type=None, is_malicious=False):
        """
        Enhanced node with attack capabilities
        
        Args:
            node_id: Unique identifier
            compression_algorithm: 'zlib', 'bz2', or 'lzma'
            compression_level: 1-9
            attack_type: None (honest) or one of:
                - 'ratio_inflation'
                - 'data_corruption'
                - 'partial_compression'
                - 'algorithm_lying'
                - 'resource_exhaustion'
            is_malicious: Boolean flag
        """
        self.node_id = node_id
        self.compression_algorithm = compression_algorithm
        self.compression_level = compression_level
        self.attack_type = attack_type
        self.is_malicious = is_malicious
        
        # Statistics
        self.blocks_won = 0
        self.total_energy_used = 0
        self.total_rewards = 0
        self.attacks_attempted = 0
        self.attacks_detected = 0
        self.successful_submissions = 0
        
        
        self.cpu_power = random.uniform(0.5, 2.0)  # CPU multiplier
        self.network_latency = random.uniform(0.01, 0.2)  # 10-200ms
        self.packet_loss_rate = random.uniform(0.0, 0.05)  # 0-5%
        self.memory_gb = random.choice([4, 8, 16, 32])  # Memory capacity
        self.reputation = 1.0  # Starts at 1.0, decreases with attacks
        
    def compress_data(self, data):
        """
        Compress data - may include malicious behavior
        
        Returns:
            dict: Submission with all metrics
        """
        # Track resources
        process = psutil.Process(os.getpid())
        start_cpu = process.cpu_times()
        start_mem = process.memory_info().rss / (1024 * 1024)
        start_time = time.time()
        
        # Calculate original hash
        original_hash = hashlib.sha256(data).hexdigest()
        original_size = len(data)
        
        # Perform compression (honest behavior)
        try:
            if self.compression_algorithm == 'zlib':
                compressed = zlib.compress(data, level=self.compression_level)
            elif self.compression_algorithm == 'bz2':
                compressed = bz2.compress(data, compresslevel=self.compression_level)
            elif self.compression_algorithm == 'lzma':
                compressed = lzma.compress(data, preset=self.compression_level)
            else:
                raise ValueError(f"Unknown algorithm: {self.compression_algorithm}")
        except Exception as e:
            print(f"Node {self.node_id} compression failed: {e}")
            return None
        
        # Calculate metrics
        end_time = time.time()
        end_cpu = process.cpu_times()
        end_mem = process.memory_info().rss / (1024 * 1024)
        
        cpu_time = (end_cpu.user - start_cpu.user) + (end_cpu.system - start_cpu.system)
        execution_time = end_time - start_time
        memory_used = end_mem - start_mem
        energy_used = cpu_time + (memory_used * 0.001)
        # ADD HETEROGENEITY EFFECTS:
        energy_used = energy_used / self.cpu_power  # Faster CPU = less time
        
        # Simulate network latency
        
        time_module.sleep(self.network_latency)
        
        # Simulate packet loss (might need retry)
        
        if random.random() < self.packet_loss_rate:
            time_module.sleep(self.network_latency * 2)  # Retry delay
        
        self.total_energy_used += energy_used
        
        self.total_energy_used += energy_used
        
        compressed_size = len(compressed)
        compression_ratio = original_size / compressed_size if compressed_size > 0 else 0
        
        # Apply attack if malicious
        if self.is_malicious and self.attack_type:
            compressed, compression_ratio = self._apply_attack(
                compressed, compression_ratio, original_size
            )
            self.attacks_attempted += 1
        
        return {
            'node_id': self.node_id,
            'compressed_data': compressed,
            'compression_ratio': compression_ratio,
            'energy_used': energy_used,
            'execution_time': execution_time,
            'memory_used': memory_used,
            'original_hash': original_hash,
            'original_size': original_size,
            'compressed_size': len(compressed),
            'algorithm': self.compression_algorithm,
            'level': self.compression_level,
            'attack_type': self.attack_type if self.is_malicious else None
        }
    
    def _apply_attack(self, compressed, compression_ratio, original_size):
        """
        Apply attack with variable intensity (sophisticated attackers)
        
        Returns:
            tuple: (modified_compressed_data, modified_ratio)
        """
        import random
        
        # Attack intensity varies (70-130%)
        intensity = random.uniform(0.7, 1.3)
        
        if self.attack_type == 'ratio_inflation':
            # Sophisticated: inflate just enough to win, not too obvious
            inflation_factor = 1.05 + (0.3 * intensity)  # 1.05x to 1.35x
            fake_ratio = compression_ratio * inflation_factor
            
            # Reduce reputation for attacking
            self.reputation = max(0.1, self.reputation - 0.05)
            
            return compressed, fake_ratio
        
        elif self.attack_type == 'data_corruption':
            # Variable corruption level
            corrupt_amount = int(len(compressed) * 0.1 * intensity)
            corrupt_point = random.randint(0, len(compressed) - corrupt_amount)
            
            corrupted = (compressed[:corrupt_point] + 
                        bytes([random.randint(0, 255) for _ in range(corrupt_amount)]) +
                        compressed[corrupt_point + corrupt_amount:])
            
            self.reputation = max(0.1, self.reputation - 0.08)
            return corrupted, compression_ratio
        
        elif self.attack_type == 'partial_compression':
            # Compress only part, sophistication varies
            keep_portion = 0.3 + (0.4 * (1.0 - intensity))  # 30-70%
            partial = compressed[:int(len(compressed) * keep_portion)]
            fake_ratio = compression_ratio * (1.2 + 0.5 * intensity)
            
            self.reputation = max(0.1, self.reputation - 0.06)
            return partial, fake_ratio
        
        elif self.attack_type == 'resource_exhaustion':
            # Variable exhaustion level
            try:
                if intensity > 0.8:
                    # High intensity: double compression
                    exhausting = lzma.compress(compressed, preset=9)
                    return exhausting, compression_ratio * 0.9
                else:
                    # Low intensity: just slow things down
                    time.sleep(0.5 * intensity)
                    return compressed, compression_ratio
            except:
                pass
            
            self.reputation = max(0.1, self.reputation - 0.04)
            return compressed, compression_ratio
        
        elif self.attack_type == 'collusion':
            # NEW ATTACK: Coordinated attack (harder to detect)
            # Multiple nodes submit identical "good" compressions
            # to crowd out honest nodes
            fake_ratio = compression_ratio * (1.01 + 0.05 * intensity)
            
            self.reputation = max(0.1, self.reputation - 0.03)
            return compressed, fake_ratio
        
        else:
            return compressed, compression_ratio
    
    def receive_reward(self, reward):
        """Record reward received"""
        self.total_rewards += reward
        self.blocks_won += 1
        self.successful_submissions += 1
    
    def record_detection(self):
        """Record that attack was detected"""
        self.attacks_detected += 1
    
    def record_success(self):
        """Record successful honest submission"""
        self.successful_submissions += 1
    
    def get_statistics(self):
        """Get node statistics"""
        return {
            'node_id': self.node_id,
            'algorithm': self.compression_algorithm,
            'level': self.compression_level,
            'is_malicious': self.is_malicious,
            'attack_type': self.attack_type,
            'blocks_won': self.blocks_won,
            'total_energy': self.total_energy_used,
            'total_rewards': self.total_rewards,
            'attacks_attempted': self.attacks_attempted,
            'attacks_detected': self.attacks_detected,
            'successful_submissions': self.successful_submissions,
            'detection_rate': (self.attacks_detected / self.attacks_attempted * 100) 
                             if self.attacks_attempted > 0 else 0
        }
    
    def __repr__(self):
        attack_str = f", attack={self.attack_type}" if self.is_malicious else ""
        return f"Node({self.node_id}, {self.compression_algorithm}{attack_str})"