"""
data/financial_data.py - Financial Data Loader
Save as: data/financial_data.py

Loads and processes financial/trading data
"""

import json
import random
import os
import math
from datetime import datetime, timedelta

class FinancialDataLoader:
    """
    Loads financial data for compression testing
    
    Data Types:
    1. Stock market tick data
    2. Transaction logs
    3. Trading records
    
    Characteristics:
    - Time-series numerical data
    - Repetitive structure
    - Moderate compression (2-4x)
    """
    
    def __init__(self, data_directory='./datasets/financial'):
        """
        Initialize financial data loader
        
        Args:
            data_directory: Directory containing financial data
        """
        self.data_directory = data_directory
        self.data_type = 'financial'
        
        # Stock symbols for realistic data
        self.symbols = [
            'AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA',
            'NVDA', 'META', 'BRK.B', 'JPM', 'V'
        ]
    
    def load_trading_data(self, filename, chunk_size_kb=100):
        """
        Load trading data from file
        
        Args:
            filename: File path
            chunk_size_kb: Size of data chunk
            
        Returns:
            bytes: Trading data
        """
        filepath = os.path.join(self.data_directory, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠️  File not found: {filepath}")
            print(f"   Generating synthetic trading data...")
            return self.generate_synthetic_trading_data(chunk_size_kb)
        
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            
            data_bytes = content.encode('utf-8')
            target_size = chunk_size_kb * 1024
            
            if len(data_bytes) > target_size:
                data_bytes = data_bytes[:target_size]
            elif len(data_bytes) < target_size:
                repeats = target_size // len(data_bytes) + 1
                data_bytes = (data_bytes * repeats)[:target_size]
            
            print(f"✅ Loaded trading data from {filename}: {len(data_bytes):,} bytes")
            return data_bytes
            
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            return self.generate_synthetic_trading_data(chunk_size_kb)
    
    def generate_synthetic_trading_data(self, size_kb=100):
        """
        Generate synthetic stock market tick data
        
        Args:
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Synthetic trading data
        """
        print(f"🔧 Generating synthetic trading data ({size_kb} KB)...")
        
        ticks = []
        num_ticks = (size_kb * 1024) // 120  # ~120 bytes per tick
        
        # Start with base prices
        prices = {symbol: random.uniform(100, 500) for symbol in self.symbols}
        
        start_time = datetime.now()
        
        for i in range(num_ticks):
            timestamp = start_time + timedelta(seconds=i)
            symbol = random.choice(self.symbols)
            
            # Simulate price movement (random walk)
            change = random.uniform(-0.5, 0.5)
            prices[symbol] = max(50, prices[symbol] + change)
            
            tick = {
                'timestamp': timestamp.isoformat(),
                'symbol': symbol,
                'price': round(prices[symbol], 2),
                'volume': random.randint(100, 10000),
                'bid': round(prices[symbol] - random.uniform(0.01, 0.10), 2),
                'ask': round(prices[symbol] + random.uniform(0.01, 0.10), 2),
                'type': random.choice(['BUY', 'SELL', 'HOLD'])
            }
            
            ticks.append(json.dumps(tick))
        
        data_string = '\n'.join(ticks)
        data_bytes = data_string.encode('utf-8')
        
        # Ensure exact size
        target_size = size_kb * 1024
        if len(data_bytes) > target_size:
            data_bytes = data_bytes[:target_size]
        elif len(data_bytes) < target_size:
            repeats = target_size // len(data_bytes) + 1
            data_bytes = (data_bytes * repeats)[:target_size]
        
        print(f"✅ Generated {len(data_bytes):,} bytes of synthetic trading data")
        return data_bytes
    
    def generate_transaction_logs(self, size_kb=100):
        """
        Generate financial transaction logs
        
        Args:
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Transaction log data
        """
        print(f"🔧 Generating transaction logs ({size_kb} KB)...")
        
        transactions = []
        num_transactions = (size_kb * 1024) // 200  # ~200 bytes per transaction
        
        for i in range(num_transactions):
            timestamp = datetime.now() - timedelta(minutes=random.randint(0, 10000))
            
            transaction = {
                'transaction_id': f'TXN{i+100000:08d}',
                'timestamp': timestamp.isoformat(),
                'account_from': f'ACC{random.randint(1000, 9999)}',
                'account_to': f'ACC{random.randint(1000, 9999)}',
                'amount': round(random.uniform(10, 10000), 2),
                'currency': random.choice(['USD', 'EUR', 'GBP', 'JPY']),
                'type': random.choice(['TRANSFER', 'PAYMENT', 'WITHDRAWAL', 'DEPOSIT']),
                'status': random.choice(['COMPLETED', 'COMPLETED', 'COMPLETED', 'PENDING']),
                'fee': round(random.uniform(0, 5), 2)
            }
            
            transactions.append(json.dumps(transaction))
        
        data_string = '\n'.join(transactions)
        data_bytes = data_string.encode('utf-8')
        
        target_size = size_kb * 1024
        if len(data_bytes) > target_size:
            data_bytes = data_bytes[:target_size]
        elif len(data_bytes) < target_size:
            repeats = target_size // len(data_bytes) + 1
            data_bytes = (data_bytes * repeats)[:target_size]
        
        print(f"✅ Generated {len(data_bytes):,} bytes of transaction logs")
        return data_bytes
    
    def get_data_characteristics(self, data):
        """
        Analyze financial data characteristics
        
        Args:
            data: Data bytes to analyze
            
        Returns:
            dict: Data characteristics
        """
        return {
            'data_type': 'Financial/Trading Data',
            'size_bytes': len(data),
            'expected_compression': '2-4x',
            'characteristics': [
                'Time-series tick data',
                'Structured JSON/CSV',
                'Repetitive field names',
                'Numerical price data',
                'Transaction records'
            ],
            'typical_use_cases': [
                'Stock market data archival',
                'Transaction logging',
                'Financial analytics',
                'Algorithmic trading systems'
            ]
        }
    
    def create_sample_datasets(self):
        """
        Create sample financial datasets
        
        Returns:
            list: Sample datasets
        """
        datasets = []
        
        print("\n📊 Creating sample financial datasets...")
        
        # Dataset 1: Stock ticks
        ticks = self.generate_synthetic_trading_data(50)
        datasets.append({
            'name': 'Stock Market Ticks',
            'data': ticks,
            'description': 'Real-time stock price tick data'
        })
        
        # Dataset 2: Transactions
        transactions = self.generate_transaction_logs(75)
        datasets.append({
            'name': 'Transaction Logs',
            'data': transactions,
            'description': 'Financial transaction records'
        })
        
        # Dataset 3: Mixed
        mixed = self.generate_synthetic_trading_data(100)
        datasets.append({
            'name': 'Mixed Financial',
            'data': mixed,
            'description': 'Combined trading and transaction data'
        })
        
        print(f"✅ Created {len(datasets)} sample financial datasets")
        return datasets
    
    def __repr__(self):
        return f"FinancialDataLoader(directory='{self.data_directory}')"


# Test
if __name__ == "__main__":
    import zlib
    
    loader = FinancialDataLoader()
    
    print("="*70)
    print("FINANCIAL DATA LOADER TEST")
    print("="*70)
    
    data = loader.generate_synthetic_trading_data(100)
    compressed = zlib.compress(data, level=6)
    ratio = len(data) / len(compressed)
    
    print(f"\nCompression Test:")
    print(f"  Original: {len(data):,} bytes")
    print(f"  Compressed: {len(compressed):,} bytes")
    print(f"  Ratio: {ratio:.2f}x")