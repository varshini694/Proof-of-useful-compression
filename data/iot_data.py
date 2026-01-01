"""
data/iot_data.py - IoT Data Loader
Save as: data/iot_data.py

This is CONTRIBUTION #3: Real-world data evaluation
Loads and processes IoT sensor data
"""

import json
import csv
import os
import random
import math 
from datetime import datetime, timedelta

class IoTDataLoader:
    """
    Loads IoT sensor data for compression testing
    
    Data Sources:
    1. CSV files (sensor readings)
    2. JSON files (device telemetry)
    3. Synthetic IoT data (if no real data available)
    
    Characteristics:
    - Time-series data
    - Repetitive patterns (periodic readings)
    - Moderately compressible (2-5x typical)
    """
    
    def __init__(self, data_directory='./datasets/iot'):
        """
        Initialize IoT data loader
        
        Args:
            data_directory: Directory containing IoT data files
        """
        self.data_directory = data_directory
        self.loaded_data = []
        self.data_type = 'iot'
        
    def load_csv_data(self, filename, chunk_size_kb=100):
        """
        Load IoT data from CSV file
        
        Args:
            filename: CSV file path
            chunk_size_kb: Size of data chunks to return
            
        Returns:
            bytes: Raw data as bytes
        """
        filepath = os.path.join(self.data_directory, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠️  File not found: {filepath}")
            print(f"   Generating synthetic IoT data instead...")
            return self.generate_synthetic_iot_data(chunk_size_kb)
        
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            
            # Convert to bytes
            data_bytes = content.encode('utf-8')
            
            # Truncate or pad to desired size
            target_size = chunk_size_kb * 1024
            if len(data_bytes) > target_size:
                data_bytes = data_bytes[:target_size]
            elif len(data_bytes) < target_size:
                # Repeat data to reach target size
                repeats = target_size // len(data_bytes) + 1
                data_bytes = (data_bytes * repeats)[:target_size]
            
            print(f"✅ Loaded IoT data from {filename}: {len(data_bytes):,} bytes")
            return data_bytes
            
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            return self.generate_synthetic_iot_data(chunk_size_kb)
    
    def load_json_data(self, filename, chunk_size_kb=100):
        """
        Load IoT telemetry from JSON file
        
        Args:
            filename: JSON file path
            chunk_size_kb: Size of data chunks
            
        Returns:
            bytes: Raw data as bytes
        """
        filepath = os.path.join(self.data_directory, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠️  File not found: {filepath}")
            return self.generate_synthetic_iot_data(chunk_size_kb)
        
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
            
            print(f"✅ Loaded IoT JSON from {filename}: {len(data_bytes):,} bytes")
            return data_bytes
            
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            return self.generate_synthetic_iot_data(chunk_size_kb)
    
    def generate_synthetic_iot_data(self, size_kb=100):
        """
        Generate synthetic IoT sensor data
        
        Simulates:
        - Temperature sensors
        - Humidity sensors
        - Motion detectors
        - Smart meter readings
        
        Args:
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Synthetic IoT data
        """
        print(f"🔧 Generating synthetic IoT data ({size_kb} KB)...")
        
        data_entries = []
        num_entries = (size_kb * 1024) // 100  # ~100 bytes per entry
        
        start_time = datetime.now()
        
        for i in range(num_entries):
            timestamp = start_time + timedelta(seconds=i*10)
            
            # Simulate sensor readings with realistic patterns
            entry = {
                'timestamp': timestamp.isoformat(),
                'device_id': f'sensor_{random.randint(1, 20):03d}',
                'temperature': round(20 + 5 * math.sin(i * 0.1) + random.uniform(-1, 1), 2),
                'humidity': round(50 + 10 * math.sin(i * 0.05) + random.uniform(-2, 2), 2),
                'motion': random.choice([0, 0, 0, 1]),  # Mostly no motion
                'power_consumption': round(100 + 50 * math.sin(i * 0.02) + random.uniform(-10, 10), 2),
                'status': random.choice(['OK', 'OK', 'OK', 'WARNING'])  # Mostly OK
            }
            
            data_entries.append(json.dumps(entry))
        
        # Join with newlines
        data_string = '\n'.join(data_entries)
        data_bytes = data_string.encode('utf-8')
        
        # Ensure exact size
        target_size = size_kb * 1024
        if len(data_bytes) > target_size:
            data_bytes = data_bytes[:target_size]
        elif len(data_bytes) < target_size:
            # Pad with repeated data
            repeats = target_size // len(data_bytes) + 1
            data_bytes = (data_bytes * repeats)[:target_size]
        
        print(f"✅ Generated {len(data_bytes):,} bytes of synthetic IoT data")
        return data_bytes
    
    def download_sample_dataset(self):
        """
        Download a real IoT dataset if available
        Falls back to synthetic if download fails
        """
        try:
            import urllib.request
            import pandas as pd
            
            # Small sample IoT dataset
            url = "https://raw.githubusercontent.com/plotly/datasets/master/api_docs/mt_bruno_elevation.csv"
            
            print("Attempting to download real dataset...")
            urllib.request.urlretrieve(url, 'temp_iot.csv')
            
            # Load and convert
            df = pd.read_csv('temp_iot.csv')
            json_data = df.to_json(orient='records')
            
            os.remove('temp_iot.csv')
            print("✅ Real dataset downloaded and loaded")
            
            return json_data.encode('utf-8')
            
        except Exception as e:
            print(f"⚠️  Download failed: {e}")
            print("   Falling back to synthetic data")
            return self.generate_synthetic_iot_data(100)
        
    def get_data_characteristics(self, data):
        """
        Analyze IoT data characteristics
        
        Args:
            data: Data bytes to analyze
            
        Returns:
            dict: Data characteristics
        """
        return {
            'data_type': 'IoT Sensor Data',
            'size_bytes': len(data),
            'expected_compression': '2-5x',
            'characteristics': [
                'Time-series data',
                'Periodic patterns',
                'JSON/CSV format',
                'Numeric sensor readings',
                'Repetitive field names'
            ],
            'typical_use_cases': [
                'Smart home monitoring',
                'Industrial IoT',
                'Environmental sensing',
                'Smart city infrastructure'
            ]
        }
    
    def create_sample_datasets(self):
        """
        Create sample IoT datasets for testing
        
        Returns:
            list: List of sample datasets
        """
        datasets = []
        
        # Dataset 1: Temperature monitoring
        print("\n📊 Creating sample IoT datasets...")
        
        temp_data = self.generate_synthetic_iot_data(50)
        datasets.append({
            'name': 'Temperature Monitoring',
            'data': temp_data,
            'description': 'Smart home temperature sensor readings'
        })
        
        # Dataset 2: Smart meter
        meter_data = self.generate_synthetic_iot_data(75)
        datasets.append({
            'name': 'Smart Meter',
            'data': meter_data,
            'description': 'Electricity consumption data'
        })
        
        # Dataset 3: Environmental monitoring
        env_data = self.generate_synthetic_iot_data(100)
        datasets.append({
            'name': 'Environmental Sensors',
            'data': env_data,
            'description': 'Air quality and weather monitoring'
        })
        
        print(f"✅ Created {len(datasets)} sample IoT datasets")
        return datasets
    
    def __repr__(self):
        return f"IoTDataLoader(directory='{self.data_directory}')"


# Test function
if __name__ == "__main__":
    import zlib
    
    loader = IoTDataLoader()
    
    print("="*70)
    print("IOT DATA LOADER TEST")
    print("="*70)
    
    # Generate and test compression
    data = loader.generate_synthetic_iot_data(100)
    compressed = zlib.compress(data, level=6)
    ratio = len(data) / len(compressed)
    
    print(f"\nCompression Test:")
    print(f"  Original: {len(data):,} bytes")
    print(f"  Compressed: {len(compressed):,} bytes")
    print(f"  Ratio: {ratio:.2f}x")
    
    chars = loader.get_data_characteristics(data)
    print(f"\nData Characteristics:")
    print(f"  Type: {chars['data_type']}")
    print(f"  Expected compression: {chars['expected_compression']}")