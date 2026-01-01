"""
adaptive/data_generator.py - Adaptive Data Generation
Save as: adaptive/data_generator.py

Generates data with controlled entropy levels for difficulty adjustment
"""

import os
import random
import hashlib

class AdaptiveDataGenerator:
    """
    Generates data with specific entropy characteristics
    
    Entropy Levels:
    - Low: Highly compressible (repeated patterns)
    - Medium: Moderately compressible (text-like)
    - High: Low compressibility (random/encrypted)
    """
    
    def __init__(self, seed=None):
        """
        Initialize data generator
        
        Args:
            seed: Random seed for reproducibility (optional)
        """
        if seed is not None:
            random.seed(seed)
        
        self.generation_count = 0
        self.entropy_distribution = {
            'low': 0,
            'medium': 0,
            'high': 0
        }
    
    def generate(self, size_kb, entropy_level):
        """
        Generate data with specified entropy
        
        Args:
            size_kb: Size in kilobytes
            entropy_level: 'low', 'medium', or 'high'
            
        Returns:
            bytes: Generated data
        """
        size_bytes = size_kb * 1024
        self.generation_count += 1
        self.entropy_distribution[entropy_level] += 1
        
        if entropy_level == 'low':
            data = self._generate_low_entropy(size_bytes)
        elif entropy_level == 'medium':
            data = self._generate_medium_entropy(size_bytes)
        elif entropy_level == 'high':
            data = self._generate_high_entropy(size_bytes)
        else:
            raise ValueError(f"Unknown entropy level: {entropy_level}")
        
        return data
    
    def _generate_low_entropy(self, size_bytes):
        """
        Generate highly compressible data (repeated patterns)
        
        Characteristics:
        - Long runs of repeated bytes
        - Simple patterns
        - Expected compression: 5-20x
        """
        # Create repeating pattern
        patterns = [
            b'A' * 100 + b'B' * 100,
            b'X' * 200,
            b'0123456789' * 20,
            b'ABCDEFGH' * 25
        ]
        
        pattern = random.choice(patterns)
        repetitions = size_bytes // len(pattern)
        data = pattern * repetitions
        
        # Pad to exact size
        if len(data) < size_bytes:
            data += pattern[:size_bytes - len(data)]
        
        return data[:size_bytes]
    
    def _generate_medium_entropy(self, size_bytes):
        """
        Generate moderately compressible data (text-like)
        
        Characteristics:
        - Mix of repeated and varied content
        - Natural language patterns
        - Expected compression: 1.5-4x
        """
        # Text-like character distribution
        # More common characters appear more often
        char_pool = (
            b'e' * 12 + b't' * 9 + b'a' * 8 + b'o' * 7 + b'i' * 7 +
            b'n' * 7 + b's' * 6 + b'h' * 6 + b'r' * 6 +
            b'bcdfgklmpuvwxyz' * 2 +
            b'    ' * 15 +  # Spaces
            b'\n' * 3       # Newlines
        )
        
        data = bytes([random.choice(char_pool) for _ in range(size_bytes)])
        return data
    
    def _generate_high_entropy(self, size_bytes):
        """
        Generate low compressibility data (random)
        
        Characteristics:
        - Cryptographically random
        - No patterns
        - Expected compression: ~1.0x (incompressible)
        """
        # Use os.urandom for high-quality randomness
        return os.urandom(size_bytes)
    
    def generate_mixed_entropy(self, size_kb, entropy_weights=None):
        """
        Generate data with mixed entropy levels
        
        Args:
            size_kb: Total size in kilobytes
            entropy_weights: Dict of entropy levels and their proportions
                           Default: {'low': 0.3, 'medium': 0.5, 'high': 0.2}
        
        Returns:
            bytes: Mixed entropy data
        """
        if entropy_weights is None:
            entropy_weights = {'low': 0.3, 'medium': 0.5, 'high': 0.2}
        
        size_bytes = size_kb * 1024
        data_parts = []
        
        for entropy, weight in entropy_weights.items():
            part_size = int(size_bytes * weight)
            if part_size > 0:
                if entropy == 'low':
                    part = self._generate_low_entropy(part_size)
                elif entropy == 'medium':
                    part = self._generate_medium_entropy(part_size)
                elif entropy == 'high':
                    part = self._generate_high_entropy(part_size)
                else:
                    continue
                data_parts.append(part)
        
        # Combine and shuffle
        combined = b''.join(data_parts)
        
        # Pad if needed
        if len(combined) < size_bytes:
            combined += self._generate_medium_entropy(size_bytes - len(combined))
        
        return combined[:size_bytes]
    
    def calculate_entropy(self, data):
        """
        Calculate Shannon entropy of data
        
        Args:
            data: Bytes to analyze
            
        Returns:
            float: Entropy value (0-8 bits per byte)
        """
        if len(data) == 0:
            return 0.0
        
        # Count byte frequencies
        frequencies = {}
        for byte in data:
            frequencies[byte] = frequencies.get(byte, 0) + 1
        
        # Calculate Shannon entropy
        entropy = 0.0
        data_len = len(data)
        
        for count in frequencies.values():
            probability = count / data_len
            if probability > 0:
                entropy -= probability * (probability.bit_length() - 1)
        
        return entropy
    
    def get_generation_stats(self):
        """
        Get statistics about generated data
        
        Returns:
            dict: Generation statistics
        """
        total = sum(self.entropy_distribution.values())
        
        return {
            'total_generated': self.generation_count,
            'by_entropy': self.entropy_distribution.copy(),
            'distribution_percent': {
                entropy: (count / total * 100) if total > 0 else 0
                for entropy, count in self.entropy_distribution.items()
            }
        }
    
    def reset_stats(self):
        """Reset generation statistics"""
        self.generation_count = 0
        self.entropy_distribution = {
            'low': 0,
            'medium': 0,
            'high': 0
        }
    
    def __repr__(self):
        return f"AdaptiveDataGenerator(generated={self.generation_count})"


# Test function
if __name__ == "__main__":
    import zlib
    
    generator = AdaptiveDataGenerator()
    
    print("="*60)
    print("ADAPTIVE DATA GENERATOR TEST")
    print("="*60)
    
    for entropy in ['low', 'medium', 'high']:
        data = generator.generate(100, entropy)
        compressed = zlib.compress(data, level=6)
        ratio = len(data) / len(compressed)
        calculated_entropy = generator.calculate_entropy(data)
        
        print(f"\n{entropy.upper()} Entropy:")
        print(f"  Original: {len(data):,} bytes")
        print(f"  Compressed: {len(compressed):,} bytes")
        print(f"  Ratio: {ratio:.2f}x")
        print(f"  Shannon Entropy: {calculated_entropy:.2f} bits/byte")
    
    print("\n" + "="*60)
    stats = generator.get_generation_stats()
    print("Generation Statistics:")
    for entropy, count in stats['by_entropy'].items():
        print(f"  {entropy}: {count} ({stats['distribution_percent'][entropy]:.1f}%)")