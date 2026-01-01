"""
core/blockchain.py - Blockchain with Enhanced Validation
Save as: core/blockchain.py
"""

import hashlib
import time
from .block import Block

class Blockchain:
    def __init__(self, reward_per_block=10):
        """
        Initialize the blockchain
        
        Args:
            reward_per_block: Reward for winning a block
        """
        self.chain = []
        self.reward_per_block = reward_per_block
        self.total_storage_saved = 0
        self.total_validation_time = 0
        self.total_rewards_distributed = 0
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block"""
        genesis_block = Block(
            index=0,
            timestamp=time.time(),
            data_hash="0" * 64,
            compressed_data=b"",
            winner_node="Genesis",
            compression_ratio=1.0,
            energy_used=0.0,
            previous_hash="0"
        )
        self.chain.append(genesis_block)
    
    def get_latest_block(self):
        """Get the most recent block"""
        return self.chain[-1]
    
    def add_block(self, winner_submission, original_data):
        """
        Add a new block to the chain
        
        Args:
            winner_submission: Winning node's submission
            original_data: Original uncompressed data
        
        Returns:
            Block: The newly added block
        """
        previous_block = self.get_latest_block()
        
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data_hash=hashlib.sha256(original_data).hexdigest(),
            compressed_data=winner_submission['compressed_data'],
            winner_node=winner_submission['node_id'],
            compression_ratio=winner_submission['compression_ratio'],
            energy_used=winner_submission['energy_used'],
            previous_hash=previous_block.hash
        )
        
        # Calculate storage saved
        storage_saved = (winner_submission['original_size'] - 
                        winner_submission['compressed_size'])
        self.total_storage_saved += storage_saved
        
        # Add rewards
        self.total_rewards_distributed += self.reward_per_block
        
        self.chain.append(new_block)
        
        print(f"\n🎉 Block #{new_block.index} added!")
        print(f"   Winner: {winner_submission['node_id']}")
        print(f"   Compression: {winner_submission['compression_ratio']:.2f}x")
        print(f"   Energy: {winner_submission['energy_used']:.6f}s")
        print(f"   Storage saved: {storage_saved:,} bytes")
        print(f"   Reward: {self.reward_per_block} tokens")
        
        return new_block
    
    def get_recent_blocks(self, n=10):
        """Get last N blocks"""
        return self.chain[-n:] if len(self.chain) >= n else self.chain[1:]
    
    def verify_chain_integrity(self):
        """Verify blockchain integrity"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check hash pointer
            if current_block.previous_hash != previous_block.hash:
                return False, f"Block {i} has invalid previous hash"
            
            # Recalculate hash
            if current_block.hash != current_block.calculate_hash():
                return False, f"Block {i} hash has been tampered"
        
        return True, "Blockchain is valid"
    
    def get_statistics(self):
        """Get blockchain statistics"""
        total_compression = sum(b.compression_ratio for b in self.chain[1:])
        avg_compression = total_compression / len(self.chain[1:]) if len(self.chain) > 1 else 0
        
        total_energy = sum(b.energy_used for b in self.chain[1:])
        avg_energy = total_energy / len(self.chain[1:]) if len(self.chain) > 1 else 0
        
        return {
            'total_blocks': len(self.chain),
            'total_storage_saved': self.total_storage_saved,
            'avg_storage_saved_per_block': self.total_storage_saved / len(self.chain[1:]) if len(self.chain) > 1 else 0,
            'avg_compression_ratio': avg_compression,
            'total_validation_time': self.total_validation_time,
            'avg_validation_time': self.total_validation_time / len(self.chain[1:]) if len(self.chain) > 1 else 0,
            'total_energy_consumed': total_energy,
            'avg_energy_per_block': avg_energy,
            'total_rewards_distributed': self.total_rewards_distributed
        }
    
    def get_block_by_index(self, index):
        """Get block by index"""
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None
    
    def get_blocks_by_winner(self, node_id):
        """Get all blocks won by a specific node"""
        return [block for block in self.chain if block.winner_node == node_id]
    
    def __repr__(self):
        return (f"Blockchain(blocks={len(self.chain)}, "
                f"storage_saved={self.total_storage_saved:,} bytes)")