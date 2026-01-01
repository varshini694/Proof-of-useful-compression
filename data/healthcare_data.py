"""
data/healthcare_data.py - Healthcare Data Loader
Save as: data/healthcare_data.py

Loads and processes healthcare/medical data
"""

import json
import random
import os
import math
from datetime import datetime, timedelta

class HealthcareDataLoader:
    """
    Loads healthcare data for compression testing
    
    Data Types:
    1. Medical records (JSON)
    2. Patient vitals (time-series)
    3. Medical images (simulated)
    
    Characteristics:
    - Structured records
    - Highly compressible (5-15x for text records)
    - Contains repetitive medical terminology
    """
    
    def __init__(self, data_directory='./datasets/healthcare'):
        """
        Initialize healthcare data loader
        
        Args:
            data_directory: Directory containing healthcare data
        """
        self.data_directory = data_directory
        self.data_type = 'healthcare'
        
        # Medical terminology for realistic data
        self.conditions = [
            'Hypertension', 'Diabetes Type 2', 'Asthma', 'COPD',
            'Coronary Artery Disease', 'Osteoarthritis', 'Depression',
            'Anxiety Disorder', 'Hypothyroidism', 'Normal Health'
        ]
        
        self.medications = [
            'Lisinopril', 'Metformin', 'Atorvastatin', 'Amlodipine',
            'Metoprolol', 'Omeprazole', 'Levothyroxine', 'Albuterol',
            'Aspirin', 'Ibuprofen', 'None'
        ]
    
    def load_medical_records(self, filename, chunk_size_kb=100):
        """
        Load medical records from file
        
        Args:
            filename: File path
            chunk_size_kb: Size of data chunk
            
        Returns:
            bytes: Medical record data
        """
        filepath = os.path.join(self.data_directory, filename)
        
        if not os.path.exists(filepath):
            print(f"⚠️  File not found: {filepath}")
            print(f"   Generating synthetic medical records...")
            return self.generate_synthetic_medical_records(chunk_size_kb)
        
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
            
            print(f"✅ Loaded medical records from {filename}: {len(data_bytes):,} bytes")
            return data_bytes
            
        except Exception as e:
            print(f"❌ Error loading {filename}: {e}")
            return self.generate_synthetic_medical_records(chunk_size_kb)
    
    def generate_synthetic_medical_records(self, size_kb=100):
        """
        Generate synthetic medical records (anonymized)
        
        Args:
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Synthetic medical records
        """
        print(f"🔧 Generating synthetic medical records ({size_kb} KB)...")
        
        records = []
        num_records = (size_kb * 1024) // 500  # ~500 bytes per record
        
        for i in range(num_records):
            record = {
                'patient_id': f'PAT{i+1000:06d}',  # Anonymized ID
                'admission_date': (datetime.now() - timedelta(days=random.randint(0, 365))).isoformat(),
                'age': random.randint(18, 85),
                'gender': random.choice(['M', 'F']),
                'vitals': {
                    'blood_pressure_systolic': random.randint(100, 180),
                    'blood_pressure_diastolic': random.randint(60, 100),
                    'heart_rate': random.randint(60, 100),
                    'temperature_f': round(random.uniform(97.0, 99.5), 1),
                    'oxygen_saturation': random.randint(95, 100)
                },
                'diagnosis': random.sample(self.conditions, random.randint(0, 3)),
                'medications': random.sample(self.medications, random.randint(0, 4)),
                'treatment_plan': 'Standard care protocol as per clinical guidelines',
                'follow_up_required': random.choice([True, False]),
                'notes': 'Patient stable. Continue current treatment regimen. Monitor vitals daily.'
            }
            
            records.append(json.dumps(record, indent=2))
        
        data_string = '\n'.join(records)
        data_bytes = data_string.encode('utf-8')
        
        # Ensure exact size
        target_size = size_kb * 1024
        if len(data_bytes) > target_size:
            data_bytes = data_bytes[:target_size]
        elif len(data_bytes) < target_size:
            repeats = target_size // len(data_bytes) + 1
            data_bytes = (data_bytes * repeats)[:target_size]
        
        print(f"✅ Generated {len(data_bytes):,} bytes of synthetic medical records")
        return data_bytes
    
    def generate_patient_vitals(self, size_kb=100):
        """
        Generate continuous patient vital signs monitoring data
        
        Args:
            size_kb: Size in kilobytes
            
        Returns:
            bytes: Patient vitals time-series
        """
        print(f"🔧 Generating patient vitals data ({size_kb} KB)...")
        
        vitals = []
        num_readings = (size_kb * 1024) // 150  # ~150 bytes per reading
        
        start_time = datetime.now()
        
        for i in range(num_readings):
            timestamp = start_time + timedelta(minutes=i*5)
            
            vital = {
                'timestamp': timestamp.isoformat(),
                'patient_id': f'PAT{random.randint(1000, 1100):06d}',
                'heart_rate': random.randint(60, 100),
                'blood_pressure': f'{random.randint(110, 140)}/{random.randint(70, 90)}',
                'respiratory_rate': random.randint(12, 20),
                'temperature': round(random.uniform(97.5, 99.0), 1),
                'spo2': random.randint(96, 100)
            }
            
            vitals.append(json.dumps(vital))
        
        data_string = '\n'.join(vitals)
        data_bytes = data_string.encode('utf-8')
        
        target_size = size_kb * 1024
        if len(data_bytes) > target_size:
            data_bytes = data_bytes[:target_size]
        elif len(data_bytes) < target_size:
            repeats = target_size // len(data_bytes) + 1
            data_bytes = (data_bytes * repeats)[:target_size]
        
        print(f"✅ Generated {len(data_bytes):,} bytes of patient vitals")
        return data_bytes
    
    def get_data_characteristics(self, data):
        """
        Analyze healthcare data characteristics
        
        Args:
            data: Data bytes to analyze
            
        Returns:
            dict: Data characteristics
        """
        return {
            'data_type': 'Healthcare/Medical Records',
            'size_bytes': len(data),
            'expected_compression': '5-15x',
            'characteristics': [
                'Structured JSON records',
                'Repetitive field names',
                'Medical terminology',
                'Numeric vital signs',
                'Highly compressible text'
            ],
            'typical_use_cases': [
                'Electronic Health Records (EHR)',
                'Patient monitoring systems',
                'Medical data archival',
                'Telemedicine applications'
            ]
        }
    
    def create_sample_datasets(self):
        """
        Create sample healthcare datasets
        
        Returns:
            list: Sample datasets
        """
        datasets = []
        
        print("\n📊 Creating sample healthcare datasets...")
        
        # Dataset 1: Medical records
        records = self.generate_synthetic_medical_records(50)
        datasets.append({
            'name': 'Medical Records',
            'data': records,
            'description': 'Patient medical records (anonymized)'
        })
        
        # Dataset 2: Patient vitals
        vitals = self.generate_patient_vitals(75)
        datasets.append({
            'name': 'Patient Vitals',
            'data': vitals,
            'description': 'Continuous vital signs monitoring'
        })
        
        # Dataset 3: Mixed healthcare data
        mixed = self.generate_synthetic_medical_records(60)
        datasets.append({
            'name': 'Mixed Healthcare',
            'data': mixed,
            'description': 'Combined healthcare records and vitals'
        })
        
        print(f"✅ Created {len(datasets)} sample healthcare datasets")
        return datasets
    
    def __repr__(self):
        return f"HealthcareDataLoader(directory='{self.data_directory}')"


# Test
if __name__ == "__main__":
    import zlib
    
    loader = HealthcareDataLoader()
    
    print("="*70)
    print("HEALTHCARE DATA LOADER TEST")
    print("="*70)
    
    data = loader.generate_synthetic_medical_records(100)
    compressed = zlib.compress(data, level=6)
    ratio = len(data) / len(compressed)
    
    print(f"\nCompression Test:")
    print(f"  Original: {len(data):,} bytes")
    print(f"  Compressed: {len(compressed):,} bytes")
    print(f"  Ratio: {ratio:.2f}x")