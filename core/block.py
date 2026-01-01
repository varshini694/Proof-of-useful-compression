"""
core/block.py - Block Structure
Save as: core/block.py
"""

import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data_hash, compressed_data, 
                 winner_node, compression_ratio, energy_used, previous_hash):
        """
        Represents a block in the blockchain
        
        Args:
            index: Block number
            timestamp: Block creation time
            data_hash: Hash of original data
            compressed_data: Winning compressed data
            winner_node: ID of winning node
            compression_ratio: Achieved compression ratio
            energy_used: Energy used by winner
            previous_hash: Hash of previous block
        """
        self.index = index
        self.timestamp = timestamp
        self.data_hash = data_hash
        self.compressed_data = compressed_data
        self.winner_node = winner_node
        self.compression_ratio = compression_ratio
        self.energy_used = energy_used
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """Calculate block hash"""
        block_string = (f"{self.index}{self.timestamp}{self.data_hash}"
                       f"{self.winner_node}{self.compression_ratio}"
                       f"{self.previous_hash}")
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def to_dict(self):
        """Convert block to dictionary"""
        return {
            'index': self.index,
            'timestamp': self.timestamp,
            'data_hash': self.data_hash,
            'winner_node': self.winner_node,
            'compression_ratio': self.compression_ratio,
            'energy_used': self.energy_used,
            'hash': self.hash,
            'previous_hash': self.previous_hash,
            'compressed_size': len(self.compressed_data)
        }
    
    def __repr__(self):
        return (f"Block(#{self.index}, winner={self.winner_node}, "
                f"ratio={self.compression_ratio:.2f}x)")