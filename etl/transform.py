"""
Transform - Data Transformation and Cleansing
Google Business Intelligence Project
"""
import pandas as pd
import numpy as np
from typing import Dict, Tuple
from datetime import datetime


class DataTransformer:
    """
    Transforms raw extracted data for loading into the data warehouse.
    Implements data cleansing, enrichment, and dimensional modeling.
    """
    
    def __init__(self):
        self.transformation_log = []
    
    def transform_sales(self, sales_df: pd.DataFrame, 
                        products_df: pd.DataFrame) -> pd.DataFrame:
        """
        Transform raw sales data into fact table format.
        
        Args:
            sales_df: Raw sales transactions
            products_df: Product data for cost lookup
            
        Returns:
            Transformed sales fact table
        """
        print("Transforming sales data...")
        
        df = sales_df.copy()
        
        # 1. Data Cleansing
        df = df.dropna(subset=['transaction_id', 'customer_id', 'product_id'])
        df = df[df['quantity'] > 0]
        df = df[df['unit_price'] > 0]
        
        # 2. Calculate derived metrics
        df['gross_amount'] = df['quantity'] * df['unit_price']
        df['discount_amount'] = df['gross_amount'] * df['discount']
        df['total_revenue'] = df['gross_amount'] - df['discount_amount']
        
        # 3. Join with products to get cost
        product_costs = products_df[['product_id', 'cost']].copy()
        df = df.merge(product_costs, on='product_id', how='left')
        
        # 4. Calculate profit
        df['total_cost'] = df['quantity'] * df['cost'].fillna(0)
        df['profit'] = df['total_revenue'] - df['total_cost']
        df['profit_margin'] = (df['profit'] / df['total_revenue']).fillna(0)
        
        # 5. Create surrogate keys
        df['sales_key'] = range(1, len(df) + 1)
        df['date_key'] = pd.to_datetime(df['transaction_date']).dt.strftime('%Y%m%d').astype(int)
        
        # 6. Select final columns
        fact_sales = df[[
            'sales_key', 'transaction_id', 'date_key', 'customer_id', 
            'product_id', 'region_id', 'quantity', 'unit_price', 
            'discount', 'total_revenue', 'total_cost', 'profit', 'profit_margin'
        ]]
        
        self._log_transformation('fact_sales', len(sales_df), len(fact_sales))
        return fact_sales
    
    def transform_customers(self, customers_df: pd.DataFrame) -> pd.DataFrame:
        """Transform customer data into dimension table"""
        print("Transforming customer data...")
        
        df = customers_df.copy()
        
        # 1. Data cleansing
        df['customer_name'] = df['customer_name'].str.strip().str.title()
        df['email'] = df['email'].str.lower()
        
        # 2. Add surrogate key
        df['customer_key'] = range(1, len(df) + 1)
        
        # 3. Add SCD Type 2 columns
        df['effective_date'] = datetime.now().date()
        df['expiry_date'] = datetime(9999, 12, 31).date()
        df['is_current'] = True
        
        dim_customer = df[[
            'customer_key', 'customer_id', 'customer_name', 'email',
            'segment', 'region_id', 'created_date', 
            'effective_date', 'expiry_date', 'is_current'
        ]]
        
        self._log_transformation('dim_customer', len(customers_df), len(dim_customer))
        return dim_customer
    
    def transform_products(self, products_df: pd.DataFrame) -> pd.DataFrame:
        """Transform product data into dimension table"""
        print("Transforming product data...")
        
        df = products_df.copy()
        
        # 1. Data cleansing
        df['product_name'] = df['product_name'].str.strip()
        df['category'] = df['category'].str.strip()
        df['subcategory'] = df['subcategory'].str.strip()
        
        # 2. Add surrogate key
        df['product_key'] = range(1, len(df) + 1)
        
        # 3. Calculate markup
        df['markup_pct'] = ((df['list_price'] - df['cost']) / df['cost'] * 100).round(2)
        
        dim_product = df[[
            'product_key', 'product_id', 'product_name', 
            'category', 'subcategory', 'brand',
            'cost', 'list_price', 'markup_pct'
        ]]
        
        self._log_transformation('dim_product', len(products_df), len(dim_product))
        return dim_product
    
    def transform_regions(self, regions_df: pd.DataFrame) -> pd.DataFrame:
        """Transform region data into dimension table"""
        print("Transforming region data...")
        
        df = regions_df.copy()
        df['region_key'] = range(1, len(df) + 1)
        
        dim_region = df[[
            'region_key', 'region_id', 'region_name',
            'country', 'state', 'city'
        ]]
        
        self._log_transformation('dim_region', len(regions_df), len(dim_region))
        return dim_region
    
    def create_date_dimension(self, start_date: str, end_date: str) -> pd.DataFrame:
        """
        Create a date dimension table.
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            
        Returns:
            Date dimension table
        """
        print("Creating date dimension...")
        
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        dim_date = pd.DataFrame({
            'date_key': date_range.strftime('%Y%m%d').astype(int),
            'date': date_range,
            'day': date_range.day,
            'day_name': date_range.day_name(),
            'day_of_week': date_range.dayofweek,
            'day_of_year': date_range.dayofyear,
            'week': date_range.isocalendar().week.values,
            'month': date_range.month,
            'month_name': date_range.month_name(),
            'quarter': date_range.quarter,
            'year': date_range.year,
            'is_weekend': date_range.dayofweek >= 5,
            'is_month_start': date_range.is_month_start,
            'is_month_end': date_range.is_month_end,
            'is_quarter_start': date_range.is_quarter_start,
            'is_quarter_end': date_range.is_quarter_end,
            'fiscal_year': date_range.year,  # Adjust if different fiscal year
            'fiscal_quarter': date_range.quarter
        })
        
        self._log_transformation('dim_date', len(date_range), len(dim_date))
        return dim_date
    
    def _log_transformation(self, table_name: str, input_rows: int, output_rows: int):
        """Log transformation details"""
        self.transformation_log.append({
            'table': table_name,
            'input_rows': input_rows,
            'output_rows': output_rows,
            'rows_filtered': input_rows - output_rows,
            'timestamp': datetime.now().isoformat()
        })
    
    def get_transformation_summary(self) -> Dict:
        """Get summary of all transformations"""
        return {
            'total_transformations': len(self.transformation_log),
            'details': self.transformation_log
        }


if __name__ == "__main__":
    transformer = DataTransformer()
    
    # Load raw data
    sales_df = pd.read_csv('../data/raw_sales.csv')
    customers_df = pd.read_csv('../data/raw_customers.csv')
    products_df = pd.read_csv('../data/raw_products.csv')
    regions_df = pd.read_csv('../data/raw_regions.csv')
    
    # Transform
    dim_date = transformer.create_date_dimension('2024-01-01', '2025-12-31')
    dim_customer = transformer.transform_customers(customers_df)
    dim_product = transformer.transform_products(products_df)
    dim_region = transformer.transform_regions(regions_df)
    fact_sales = transformer.transform_sales(sales_df, products_df)
    
    # Save transformed data
    dim_date.to_csv('../data/dim_date.csv', index=False)
    dim_customer.to_csv('../data/dim_customer.csv', index=False)
    dim_product.to_csv('../data/dim_product.csv', index=False)
    dim_region.to_csv('../data/dim_region.csv', index=False)
    fact_sales.to_csv('../data/fact_sales.csv', index=False)
    
    # Print summary
    print("\n" + "="*50)
    print("TRANSFORMATION SUMMARY")
    print("="*50)
    for log in transformer.transformation_log:
        print(f"{log['table']}: {log['input_rows']:,} → {log['output_rows']:,} rows")
