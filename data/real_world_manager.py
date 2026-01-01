"""
data/real_world_manager.py - Real-World Data Manager
Save as: data/real_world_manager.py

Central manager for all real-world data loaders
"""

from .iot_data import IoTDataLoader
from .healthcare_data import HealthcareDataLoader
from .financial_data import FinancialDataLoader
import zlib

class RealWorldDataManager:
    """
    Manages all real-world data sources
    
    Provides unified interface for:
    - IoT sensor data
    - Healthcare records
    - Financial transactions
    """
    
    def __init__(self):
        """Initialize all data loaders"""
        self.iot_loader = IoTDataLoader()
        self.healthcare_loader = HealthcareDataLoader()
        self.financial_loader = FinancialDataLoader()
        
        self.data_types = ['iot', 'healthcare', 'financial']
        self.loaded_datasets = {}
    
    def load_dataset(self, data_type, size_kb=100):
        """
        Load dataset of specified type
        
        Args:
            data_type: 'iot', 'healthcare', or 'financial'
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Loaded data
        """
        if data_type == 'iot':
            return self.iot_loader.generate_synthetic_iot_data(size_kb)
        elif data_type == 'healthcare':
            return self.healthcare_loader.generate_synthetic_medical_records(size_kb)
        elif data_type == 'financial':
            return self.financial_loader.generate_synthetic_trading_data(size_kb)
        else:
            raise ValueError(f"Unknown data type: {data_type}")
    
    def create_all_sample_datasets(self):
        """
        Create sample datasets from all sources
        
        Returns:
            dict: Dictionary of all datasets
        """
        print("\n" + "="*70)
        print("CREATING ALL REAL-WORLD SAMPLE DATASETS")
        print("="*70)
        
        all_datasets = {}
        
        # IoT datasets
        print("\n📡 IoT Data:")
        iot_datasets = self.iot_loader.create_sample_datasets()
        all_datasets['iot'] = iot_datasets
        
        # Healthcare datasets
        print("\n🏥 Healthcare Data:")
        healthcare_datasets = self.healthcare_loader.create_sample_datasets()
        all_datasets['healthcare'] = healthcare_datasets
        
        # Financial datasets
        print("\n💰 Financial Data:")
        financial_datasets = self.financial_loader.create_sample_datasets()
        all_datasets['financial'] = financial_datasets
        
        self.loaded_datasets = all_datasets
        
        total_datasets = sum(len(datasets) for datasets in all_datasets.values())
        print(f"\n✅ Total datasets created: {total_datasets}")
        
        return all_datasets
    
    def analyze_compression_potential(self):
        """
        Analyze compression potential of all data types
        
        Returns:
            dict: Compression analysis for each data type
        """
        print("\n" + "="*70)
        print("COMPRESSION POTENTIAL ANALYSIS")
        print("="*70)
        
        results = {}
        
        for data_type in self.data_types:
            print(f"\n📊 {data_type.upper()} Data:")
            
            # Generate sample data
            data = self.load_dataset(data_type, 100)
            
            # Test with different algorithms
            algorithms = [
                ('zlib', lambda d: zlib.compress(d, level=6)),
                ('zlib-max', lambda d: zlib.compress(d, level=9)),
            ]
            
            try:
                import bz2
                algorithms.append(('bz2', lambda d: bz2.compress(d, compresslevel=6)))
            except:
                pass
            
            try:
                import lzma
                algorithms.append(('lzma', lambda d: lzma.compress(d, preset=6)))
            except:
                pass
            
            algo_results = {}
            
            for algo_name, compress_func in algorithms:
                try:
                    compressed = compress_func(data)
                    ratio = len(data) / len(compressed)
                    algo_results[algo_name] = {
                        'original_size': len(data),
                        'compressed_size': len(compressed),
                        'ratio': ratio,
                        'savings_percent': (1 - len(compressed)/len(data)) * 100
                    }
                    print(f"  {algo_name:12s}: {ratio:5.2f}x compression ({algo_results[algo_name]['savings_percent']:.1f}% savings)")
                except Exception as e:
                    print(f"  {algo_name:12s}: Failed - {e}")
            
            results[data_type] = algo_results
        
        return results
    
    def get_mixed_workload(self, num_chunks=10, chunk_size_kb=100):
        """
        Create mixed workload with all data types
        
        Args:
            num_chunks: Number of data chunks
            chunk_size_kb: Size per chunk
            
        Returns:
            list: List of (data_type, data) tuples
        """
        print(f"\n🔀 Creating mixed workload: {num_chunks} chunks of {chunk_size_kb}KB each")
        
        import random
        workload = []
        
        for i in range(num_chunks):
            data_type = random.choice(self.data_types)
            data = self.load_dataset(data_type, chunk_size_kb)
            workload.append((data_type, data))
            print(f"  Chunk {i+1}: {data_type:12s} ({len(data):,} bytes)")
        
        return workload
    
    def print_data_summary(self):
        """Print summary of all data types"""
        print("\n" + "="*70)
        print("REAL-WORLD DATA SUMMARY")
        print("="*70)
        
        for data_type in self.data_types:
            print(f"\n📊 {data_type.upper()}:")
            
            if data_type == 'iot':
                chars = self.iot_loader.get_data_characteristics(b'')
            elif data_type == 'healthcare':
                chars = self.healthcare_loader.get_data_characteristics(b'')
            elif data_type == 'financial':
                chars = self.financial_loader.get_data_characteristics(b'')
            
            print(f"  Type: {chars['data_type']}")
            print(f"  Expected Compression: {chars['expected_compression']}")
            print(f"  Characteristics:")
            for char in chars['characteristics']:
                print(f"    - {char}")
            print(f"  Use Cases:")
            for use_case in chars['typical_use_cases'][:2]:
                print(f"    - {use_case}")
    
    def __repr__(self):
        return f"RealWorldDataManager(types={self.data_types})"


# Test
if __name__ == "__main__":
    manager = RealWorldDataManager()
    
    # Create all datasets
    manager.create_all_sample_datasets()
    
    # Analyze compression
    manager.analyze_compression_potential()
    
    # Print summary
    manager.print_data_summary()
    
    # Create mixed workload
    workload = manager.get_mixed_workload(5, 50)