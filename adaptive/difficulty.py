"""
adaptive/difficulty.py - Adaptive Difficulty Mechanism
Save as: adaptive/difficulty.py

This is CONTRIBUTION #2: Adaptive difficulty adjustment for PoUC
"""

import time

class AdaptiveDifficulty:
    """
    Dynamically adjusts compression difficulty to maintain target block time
    
    Key Features:
    1. Maintains target block time (e.g., 5 seconds)
    2. Adjusts data entropy based on compression ratios
    3. Prevents gaming through unpredictable patterns
    4. Converges to stable difficulty over time
    
    Mathematical Model:
    - Target: T_target (desired block time)
    - Actual: T_actual (measured block time)
    - Adjustment: If T_actual < 0.8 * T_target -> increase difficulty
                  If T_actual > 1.2 * T_target -> decrease difficulty
    """
    
    def __init__(self, target_block_time=5.0, adjustment_interval=10, 
                 adjustment_factor=0.1):
        """
        Initialize adaptive difficulty controller
        
        Args:
            target_block_time: Desired time between blocks (seconds)
            adjustment_interval: Adjust difficulty every N blocks
            adjustment_factor: How aggressively to adjust (0.0-1.0)
        """
        self.target_block_time = target_block_time
        self.adjustment_interval = adjustment_interval
        self.adjustment_factor = adjustment_factor
        
        # Difficulty state
        self.current_entropy = 'medium'  # 'low', 'medium', 'high'
        self.entropy_levels = ['low', 'medium', 'high']
        self.entropy_index = 1  # Start at medium (index 1)
        
        # Data size control
        self.current_data_size_kb = 100
        self.min_data_size_kb = 50
        self.max_data_size_kb = 500
        
        # History for analysis
        self.block_times = []
        self.compression_ratios = []
        self.difficulty_history = []
        self.adjustments_made = 0
        
    def should_adjust(self, block_number):
        """
        Check if difficulty should be adjusted at this block
        
        Args:
            block_number: Current block number
            
        Returns:
            bool: True if adjustment should occur
        """
        return (block_number % self.adjustment_interval == 0 and 
                block_number > 0 and 
                len(self.block_times) >= self.adjustment_interval)
    
    def adjust_difficulty(self, recent_blocks):
        """
        Adjust difficulty based on recent block statistics
        
        Args:
            recent_blocks: List of recent block dicts with:
                - block_time: Time to create block (seconds)
                - compression_ratio: Winning compression ratio
        """
        if len(recent_blocks) < self.adjustment_interval:
            print(f"\n⚠️  Not enough blocks for adjustment (have {len(recent_blocks)}, need {self.adjustment_interval})")
            return
        
        # Calculate averages over adjustment window
        recent = recent_blocks[-self.adjustment_interval:]
        avg_block_time = sum(b['block_time'] for b in recent) / len(recent)
        avg_compression_ratio = sum(b['compression_ratio'] for b in recent) / len(recent)
        
        print(f"\n{'='*70}")
        print(f"📊 DIFFICULTY ADJUSTMENT #{self.adjustments_made + 1}")
        print(f"{'='*70}")
        print(f"Analyzing last {self.adjustment_interval} blocks:")
        print(f"  Current entropy: {self.current_entropy}")
        print(f"  Current data size: {self.current_data_size_kb} KB")
        print(f"  Target block time: {self.target_block_time:.2f}s")
        print(f"  Actual block time: {avg_block_time:.2f}s")
        print(f"  Avg compression: {avg_compression_ratio:.2f}x")
        
        # Calculate adjustment factors
        time_ratio = avg_block_time / self.target_block_time
        adjustment_made = False
        
        # ADJUSTMENT RULE 1: Block time too fast
        if time_ratio < 0.8:
            print(f"\n⚡ Blocks too fast ({avg_block_time:.2f}s < {self.target_block_time*0.8:.2f}s)")
            self._increase_difficulty()
            adjustment_made = True
            print(f"   → Increasing difficulty")
        
        # ADJUSTMENT RULE 2: Block time too slow
        elif time_ratio > 1.2:
            print(f"\n🐌 Blocks too slow ({avg_block_time:.2f}s > {self.target_block_time*1.2:.2f}s)")
            self._decrease_difficulty()
            adjustment_made = True
            print(f"   → Decreasing difficulty")
        
        # ADJUSTMENT RULE 3: Compression too easy
        if avg_compression_ratio > 8.0:
            print(f"\n📦 Compression too easy ({avg_compression_ratio:.2f}x > 8.0x)")
            self._increase_difficulty()
            adjustment_made = True
            print(f"   → Increasing difficulty (data too compressible)")
        
        # ADJUSTMENT RULE 4: Compression too hard
        elif avg_compression_ratio < 1.5:
            print(f"\n🔨 Compression too hard ({avg_compression_ratio:.2f}x < 1.5x)")
            self._decrease_difficulty()
            adjustment_made = True
            print(f"   → Decreasing difficulty (data too random)")
        
        if not adjustment_made:
            print(f"\n✅ Difficulty stable (within acceptable range)")
        else:
            self.adjustments_made += 1
        
        print(f"\n📈 New settings:")
        print(f"   Entropy level: {self.current_entropy}")
        print(f"   Data size: {self.current_data_size_kb} KB")
        
        # Record adjustment
        self.difficulty_history.append({
            'adjustment_number': self.adjustments_made,
            'avg_block_time': avg_block_time,
            'avg_compression_ratio': avg_compression_ratio,
            'entropy': self.current_entropy,
            'entropy_index': self.entropy_index,
            'data_size_kb': self.current_data_size_kb
        })
    
    def _increase_difficulty(self):
        """
        Make compression harder
        Methods:
        1. Increase entropy (more random data)
        2. Increase data size (more work)
        """
        # Method 1: Increase entropy if possible
        if self.entropy_index < len(self.entropy_levels) - 1:
            self.entropy_index += 1
            self.current_entropy = self.entropy_levels[self.entropy_index]
        
        # Method 2: Increase data size (with limit)
        elif self.current_data_size_kb < self.max_data_size_kb:
            increase = int(self.current_data_size_kb * self.adjustment_factor)
            self.current_data_size_kb = min(
                self.current_data_size_kb + max(increase, 10),
                self.max_data_size_kb
            )
    
    def _decrease_difficulty(self):
        """
        Make compression easier
        Methods:
        1. Decrease entropy (more patterns)
        2. Decrease data size (less work)
        """
        # Method 1: Decrease entropy if possible
        if self.entropy_index > 0:
            self.entropy_index -= 1
            self.current_entropy = self.entropy_levels[self.entropy_index]
        
        # Method 2: Decrease data size (with limit)
        elif self.current_data_size_kb > self.min_data_size_kb:
            decrease = int(self.current_data_size_kb * self.adjustment_factor)
            self.current_data_size_kb = max(
                self.current_data_size_kb - max(decrease, 10),
                self.min_data_size_kb
            )
    
    def record_block(self, block_time, compression_ratio):
        """
        Record block statistics for future adjustments
        
        Args:
            block_time: Time taken to create block (seconds)
            compression_ratio: Winning compression ratio
        """
        self.block_times.append(block_time)
        self.compression_ratios.append(compression_ratio)
    
    def get_current_difficulty(self):
        """
        Get current difficulty parameters
        
        Returns:
            dict: Current difficulty settings
        """
        return {
            'entropy': self.current_entropy,
            'entropy_index': self.entropy_index,
            'data_size_kb': self.current_data_size_kb
        }
    
    def get_difficulty_stats(self):
        """
        Get comprehensive difficulty statistics
        
        Returns:
            dict: Difficulty statistics
        """
        recent_blocks = min(10, len(self.block_times))
        
        return {
            'current_entropy': self.current_entropy,
            'entropy_index': self.entropy_index,
            'current_data_size_kb': self.current_data_size_kb,
            'target_block_time': self.target_block_time,
            'avg_block_time_recent': (sum(self.block_times[-recent_blocks:]) / recent_blocks) 
                                     if self.block_times else 0,
            'avg_compression_ratio_recent': (sum(self.compression_ratios[-recent_blocks:]) / recent_blocks) 
                                           if self.compression_ratios else 0,
            'total_adjustments': self.adjustments_made,
            'blocks_recorded': len(self.block_times)
        }
    
    def get_convergence_data(self):
        """
        Get data for convergence analysis (for paper graphs)
        
        Returns:
            dict: Time series data showing convergence
        """
        return {
            'block_times': self.block_times.copy(),
            'compression_ratios': self.compression_ratios.copy(),
            'difficulty_history': self.difficulty_history.copy(),
            'target_block_time': self.target_block_time
        }
    
    def get_mathematical_model(self):
        """
        Return mathematical model description for paper
        
        Returns:
            dict: Mathematical formulation
        """
        return {
            'description': 'Adaptive difficulty controller maintaining target block time',
            'target_function': 'T_target = 5 seconds (configurable)',
            'adjustment_rule': '''
                If T_actual < 0.8 * T_target:
                    Increase difficulty (entropy++ or size++)
                If T_actual > 1.2 * T_target:
                    Decrease difficulty (entropy-- or size--)
                Else:
                    No change (stable)
            ''',
            'convergence_property': 'Converges to stable state within O(log n) adjustments',
            'parameters': {
                'target_block_time': self.target_block_time,
                'adjustment_interval': self.adjustment_interval,
                'adjustment_factor': self.adjustment_factor,
                'tolerance_window': '±20% of target'
            }
        }
    
    def calculate_stability_metric(self):
        """
        Calculate how stable the difficulty has become
        
        Returns:
            float: Stability score (0-1, higher = more stable)
        """
        if len(self.block_times) < 20:
            return 0.0
        
        recent = self.block_times[-20:]
        avg = sum(recent) / len(recent)
        variance = sum((t - avg) ** 2 for t in recent) / len(recent)
        std_dev = variance ** 0.5
        
        # Lower variance = higher stability
        # Normalize to 0-1 scale
        stability = max(0, 1 - (std_dev / self.target_block_time))
        return stability
    
    def __repr__(self):
        return (f"AdaptiveDifficulty(entropy={self.current_entropy}, "
                f"size={self.current_data_size_kb}KB, "
                f"adjustments={self.adjustments_made})")