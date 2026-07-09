# load_data.py
# Purpose: Load large CSV files into MySQL quickly using Pandas and SQLAlchemy

import pandas as pd
from sqlalchemy import create_engine
import os
import time

# Create MySQL Engine (Fast connection for Pandas)
engine = create_engine("mysql+pymysql://root:ambuj123@localhost/data_quality_db")

# Path to the dataset folder
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dataset_dir = os.path.join(base_dir, 'dataset')

def load_csv_to_mysql(file_name, table_name):
    file_path = os.path.join(dataset_dir, file_name)
    print(f"Reading {file_name} from dataset folder...")
    
    try:
        # Step 1: Read the CSV into memory
        df = pd.read_csv(file_path)
        if table_name == 'products_stg':
            df = df.rename(columns={
                'product_name_lenght': 'product_name_length',
                'product_description_lenght': 'product_description_length'
            })
        
        print(f"Loading {len(df)} rows into '{table_name}' table...")
        start_time = time.time()
        
        # Step 2: Push data to MySQL in chunks of 10,000 rows
        df.to_sql(name=table_name, con=engine, if_exists='append', index=False, chunksize=10000)
        
        print(f"[SUCCESS] Took {round(time.time() - start_time, 2)} seconds.\n")
    except Exception as e:
        print(f"[FAILED] Failed to load {file_name}: {e}\n")

if __name__ == "__main__":
    print("--- Starting Super Fast Data Ingestion ---\n")
    
    # 1. Customers Data (approx 99k rows)
    # load_csv_to_mysql('olist_customers_dataset.csv', 'customers_stg')
    
    # 2. Orders Data (approx 99k rows)
    # load_csv_to_mysql('olist_orders_dataset.csv', 'orders_stg')
    
    # 3. Order Items Data (approx 112k rows)
    # load_csv_to_mysql('olist_order_items_dataset.csv', 'order_items_stg')
    
    # 4. Products Data (approx 32k rows)
    load_csv_to_mysql('olist_products_dataset.csv', 'products_stg')
    
    print("--- 🚀 All Data Loaded Successfully ---")
