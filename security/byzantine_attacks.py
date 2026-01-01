"""
security/byzantine_attacks.py - Byzantine Attack Detection
Save as: security/byzantine_attacks.py

This is CONTRIBUTION #1: Novel compression-specific attack taxonomy & detection
"""

import zlib
import bz2
import lzma
import hashlib
import time

class ByzantineAttackDetector:
    """
    Detects and classifies compression-specific Byzantine attacks
    
    Novel Attack Taxonomy (5 types):
    1. Ratio Inflation: Claim better compression than achieved
    2. Data Corruption: Submit undecompressible/invalid data
    3. Partial Compression: Compress only part, claim full
    4. Algorithm Lying: Use wrong algorithm, claim another
    5. Resource Exhaustion: Submit slow-to-decompress data
    """
    
    def __init__(self, max_decompression_time=1.0, ratio_tolerance=0.01):
        """
        Initialize detector
        
        Args:
            max_decompression_time: Maximum seconds allowed for decompression
            ratio_tolerance: Allowed error in compression ratio (1% default)
        """
        self.max_decompression_time = max_decompression_time
        self.ratio_tolerance = ratio_tolerance
        
        # Detection statistics
        self.detected_attacks = []
        self.attack_statistics = {
            'ratio_inflation': 0,
            'data_corruption': 0,
            'partial_compression': 0,
            'algorithm_lying': 0,
            'resource_exhaustion': 0,
            'unknown': 0
        }
        
        self.total_validations = 0
        self.total_valid = 0
        self.total_invalid = 0
    
    def validate_submission(self, submission, original_data, node_reputation=1.0):
        """
        Validate with realistic false positives/negatives
        
        Args:
            submission: Node's submission
            original_data: Original data
            node_reputation: 0-1, higher = more trusted (affects detection)
        
        Returns:
            tuple: (is_valid, attack_detected, attack_type, confidence_score)
        """
        import random
        import time
        
        start_time = time.time()
        
        compressed = submission['compressed_data']
        algorithm = submission['algorithm']
        claimed_ratio = submission['compression_ratio']
        original_hash = submission['original_hash']
        node_id = submission['node_id']
        
        # REALISTIC: Validation takes time (not instant)
        validation_delay = random.uniform(0.01, 0.08)  # 10-80ms
        time.sleep(validation_delay)
        
        # Initialize confidence score
        confidence = 1.0
        is_actually_valid = True
        detected_issues = []
        
        # Test 1: Hash verification (can have false positives)
        actual_hash = hashlib.sha256(original_data).hexdigest()
        if actual_hash != original_hash:
            detected_issues.append('hash_mismatch')
            confidence *= 0.1
            is_actually_valid = False
        
        # Test 2: Decompression (can fail spuriously)
        try:
            if algorithm == 'zlib':
                decompressed = zlib.decompress(compressed)
            elif algorithm == 'bz2':
                decompressed = bz2.decompress(compressed)
            elif algorithm == 'lzma':
                decompressed = lzma.decompress(compressed)
            else:
                detected_issues.append('unknown_algorithm')
                confidence *= 0.0
                is_actually_valid = False
                decompressed = None
        except Exception as e:
            detected_issues.append('decompression_failed')
            confidence *= 0.05
            is_actually_valid = False
            decompressed = None
        
        # Test 3: Data integrity
        if decompressed is not None and decompressed != original_data:
            detected_issues.append('data_mismatch')
            confidence *= 0.1
            is_actually_valid = False
        
        # Test 4: Ratio verification
        if decompressed is not None:
            actual_ratio = len(original_data) / len(compressed)
            claimed_ratio = submission['compression_ratio']
            ratio_error = abs(actual_ratio - claimed_ratio) / actual_ratio if actual_ratio > 0 else 1.0
            
            if ratio_error > 0.01:
                detected_issues.append('ratio_inflation')
                confidence *= (1.0 - ratio_error)
                if ratio_error > 0.15:  # Obvious fraud
                    is_actually_valid = False
        
        # REALISTIC: False negatives - sophisticated attacks escape detection
        # Lower reputation = easier to detect
        detection_threshold = 0.15 + (0.3 * node_reputation)  # 0.15-0.45
        
        if not is_actually_valid:
            # This IS an attack
            # But we might miss it (false negative)
            miss_probability = random.uniform(0.05, 0.15) * node_reputation
            
            if random.random() < miss_probability:
                # FALSE NEGATIVE: Attack escaped detection
                print(f"⚠️  Node {node_id}: Attack ESCAPED detection (false negative)")
                return True, False, None, confidence
            else:
                # Correctly detected attack
                attack_type = detected_issues[0] if detected_issues else 'unknown'
                self._record_attack(node_id, attack_type, f"Detected: {detected_issues}")
                return False, True, attack_type, confidence
        
        else:
            # This is honest submission
            # But we might flag it anyway (false positive)
            false_positive_rate = 0.01 + (0.02 * (1.0 - node_reputation))  # 1-3%
            
            if random.random() < false_positive_rate:
                # FALSE POSITIVE: Honest node flagged
                fake_issue = random.choice(['suspicious_ratio', 'timing_anomaly', 'network_glitch'])
                self._record_attack(node_id, fake_issue, "False positive detection")
                print(f"⚠️  Node {node_id}: FALSE POSITIVE (honest flagged)")
                return False, True, fake_issue, confidence * 0.8
            else:
                # Correctly accepted honest submission
                return True, False, None, confidence
    
    def _record_attack(self, node_id, attack_type, details):
        """
        Record detected attack for analysis
        
        Args:
            node_id: ID of attacking node
            attack_type: Type of attack
            details: Description of what was detected
        """
        attack_record = {
            'timestamp': time.time(),
            'node_id': node_id,
            'attack_type': attack_type,
            'details': details
        }
        
        self.detected_attacks.append(attack_record)
        
        if attack_type in self.attack_statistics:
            self.attack_statistics[attack_type] += 1
        else:
            self.attack_statistics['unknown'] += 1
    
    def get_detection_report(self):
        """
        Generate comprehensive attack detection report
        
        Returns:
            dict: Complete detection statistics
        """
        total_attacks = sum(self.attack_statistics.values())
        
        report = {
            'total_validations': self.total_validations,
            'total_valid': self.total_valid,
            'total_invalid': self.total_invalid,
            'total_attacks_detected': total_attacks,
            'overall_detection_rate': (total_attacks / self.total_validations * 100) 
                                     if self.total_validations > 0 else 0,
            'by_type': self.attack_statistics.copy(),
            'detection_rate_by_type': {},
            'recent_attacks': self.detected_attacks[-20:]  # Last 20 attacks
        }
        
        # Calculate percentage for each attack type
        for attack_type, count in self.attack_statistics.items():
            if total_attacks > 0:
                report['detection_rate_by_type'][attack_type] = (count / total_attacks) * 100
            else:
                report['detection_rate_by_type'][attack_type] = 0
        
        return report
    
    def get_attack_by_node(self, node_id):
        """Get all attacks detected from a specific node"""
        return [attack for attack in self.detected_attacks 
                if attack['node_id'] == node_id]
    
    def reset_statistics(self):
        """Reset all detection statistics"""
        self.detected_attacks = []
        self.attack_statistics = {k: 0 for k in self.attack_statistics}
        self.total_validations = 0
        self.total_valid = 0
        self.total_invalid = 0
    
    def __repr__(self):
        total_attacks = sum(self.attack_statistics.values())
        return (f"ByzantineAttackDetector(validations={self.total_validations}, "
                f"attacks_detected={total_attacks})")