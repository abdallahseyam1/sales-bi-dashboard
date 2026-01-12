"""
Extract - Data Extraction from Source Systems
Google Business Intelligence Project
"""
import pandas as pd
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import random
import json


class DataExtractor:
    """
    Extracts data from various source systems.
    Simulates real-world data extraction scenarios.
    """
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.extraction_log = []
    
    def _load_config(self, config_path: str) -> dict:
        """Load extraction configuration"""
        if config_path:
            with open(config_path, 'r') as f:
                return json.load(f)
        return {
            "sources": {
                "sales": "database",
                "customers": "api",
                "products": "file"
            }
        }
    
    def extract_sales_data(self, start_date: str, end_date: str) -> pd.DataFrame:
        """
        Extract sales transactions from source system.
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            
        Returns:
            DataFrame with sales data
        """
        print(f"Extracting sales data from {start_date} to {end_date}...")
        
        # Generate sample sales data
        num_records = 10000
        
        data = {
            'transaction_id': [f'TXN-{i:06d}' for i in range(num_records)],
            'transaction_date': [
                datetime.strptime(start_date, '%Y-%m-%d') + 
                timedelta(days=random.randint(0, 365))
                for _ in range(num_records)
            ],
            'customer_id': [f'CUST-{random.randint(1, 500):04d}' for _ in range(num_records)],
            'product_id': [f'PROD-{random.randint(1, 100):03d}' for _ in range(num_records)],
            'quantity': [random.randint(1, 20) for _ in range(num_records)],
            'unit_price': [round(random.uniform(10, 500), 2) for _ in range(num_records)],
            'discount': [round(random.uniform(0, 0.3), 2) for _ in range(num_records)],
            'region_id': [random.choice(['R001', 'R002', 'R003', 'R004', 'R005']) for _ in range(num_records)]
        }
        
        df = pd.DataFrame(data)
        
        self._log_extraction('sales', len(df))
        return df
    
    def extract_customer_data(self) -> pd.DataFrame:
        """Extract customer master data"""
        print("Extracting customer data...")
        
        segments = ['Enterprise', 'Mid-Market', 'SMB', 'Consumer']
        
        data = {
            'customer_id': [f'CUST-{i:04d}' for i in range(1, 501)],
            'customer_name': [f'Customer {i}' for i in range(1, 501)],
            'email': [f'customer{i}@example.com' for i in range(1, 501)],
            'segment': [random.choice(segments) for _ in range(500)],
            'region_id': [random.choice(['R001', 'R002', 'R003', 'R004', 'R005']) for _ in range(500)],
            'created_date': [
                datetime.now() - timedelta(days=random.randint(30, 1000))
                for _ in range(500)
            ]
        }
        
        df = pd.DataFrame(data)
        self._log_extraction('customers', len(df))
        return df
    
    def extract_product_data(self) -> pd.DataFrame:
        """Extract product catalog data"""
        print("Extracting product data...")
        
        categories = {
            'Electronics': ['Phones', 'Laptops', 'Tablets', 'Accessories'],
            'Furniture': ['Chairs', 'Desks', 'Storage', 'Lighting'],
            'Office Supplies': ['Paper', 'Pens', 'Binders', 'Labels']
        }
        
        products = []
        for i in range(1, 101):
            category = random.choice(list(categories.keys()))
            subcategory = random.choice(categories[category])
            products.append({
                'product_id': f'PROD-{i:03d}',
                'product_name': f'{subcategory} Item {i}',
                'category': category,
                'subcategory': subcategory,
                'brand': f'Brand {random.choice(["A", "B", "C", "D", "E"])}',
                'cost': round(random.uniform(5, 300), 2),
                'list_price': round(random.uniform(10, 500), 2)
            })
        
        df = pd.DataFrame(products)
        self._log_extraction('products', len(df))
        return df
    
    def extract_region_data(self) -> pd.DataFrame:
        """Extract region/geography data"""
        print("Extracting region data...")
        
        regions = [
            {'region_id': 'R001', 'region_name': 'Northeast', 'country': 'USA', 'state': 'New York', 'city': 'New York'},
            {'region_id': 'R002', 'region_name': 'Southeast', 'country': 'USA', 'state': 'Florida', 'city': 'Miami'},
            {'region_id': 'R003', 'region_name': 'Midwest', 'country': 'USA', 'state': 'Illinois', 'city': 'Chicago'},
            {'region_id': 'R004', 'region_name': 'Southwest', 'country': 'USA', 'state': 'Texas', 'city': 'Houston'},
            {'region_id': 'R005', 'region_name': 'West', 'country': 'USA', 'state': 'California', 'city': 'Los Angeles'}
        ]
        
        df = pd.DataFrame(regions)
        self._log_extraction('regions', len(df))
        return df
    
    def _log_extraction(self, source: str, record_count: int):
        """Log extraction details"""
        self.extraction_log.append({
            'source': source,
            'records': record_count,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_extraction_summary(self) -> Dict:
        """Get summary of all extractions"""
        return {
            'total_extractions': len(self.extraction_log),
            'total_records': sum(log['records'] for log in self.extraction_log),
            'details': self.extraction_log
        }


if __name__ == "__main__":
    extractor = DataExtractor()
    
    # Extract all data
    sales_df = extractor.extract_sales_data('2024-01-01', '2024-12-31')
    customers_df = extractor.extract_customer_data()
    products_df = extractor.extract_product_data()
    regions_df = extractor.extract_region_data()
    
    # Save to CSV
    sales_df.to_csv('../data/raw_sales.csv', index=False)
    customers_df.to_csv('../data/raw_customers.csv', index=False)
    products_df.to_csv('../data/raw_products.csv', index=False)
    regions_df.to_csv('../data/raw_regions.csv', index=False)
    
    # Print summary
    print("\n" + "="*50)
    print("EXTRACTION SUMMARY")
    print("="*50)
    summary = extractor.get_extraction_summary()
    print(f"Total Extractions: {summary['total_extractions']}")
    print(f"Total Records: {summary['total_records']:,}")
