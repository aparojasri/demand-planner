import pandas as pd
import numpy as np
from datetime import timedelta

def process_real_data():
    print("⏳ Loading real-world dataset...")
    try:
        # Load Real Data (Kaggle Store Sales)
        df = pd.read_csv('train.csv', usecols=['date', 'store_nbr', 'family', 'sales', 'onpromotion'])
    except FileNotFoundError:
        print("❌ Error: 'train.csv' not found. Please download it from Kaggle.")
        return

    # Filter for "Dark Store #44" (Beverages Category) - High Volume
    mask = (df['store_nbr'] == 44) & (df['family'] == 'BEVERAGES')
    df = df.loc[mask].copy()
    
    # Standardize Columns
    df = df.rename(columns={'date': 'ds', 'sales': 'y', 'onpromotion': 'promo_active'})
    df['ds'] = pd.to_datetime(df['ds'])
    
    # --- FEATURE 1: TIME MACHINE (Shift 2017 data to Today) ---
    max_date_in_data = df['ds'].max()
    target_date = pd.Timestamp.now().normalize() # Today
    delta = target_date - max_date_in_data
    df['ds'] = df['ds'] + delta
    
    # --- FEATURE 2: FINANCIAL LAYER (NEW) ---
    # Selling Price ~₹100, Margin 30%
    np.random.seed(42) 
    df['price'] = np.random.uniform(95, 105, len(df)) # Price fluctuates slightly
    df['cost'] = df['price'] * 0.70 
    
    # --- FEATURE 3: OPS SIMULATION (Inventory) ---
    inventory = []
    current_stock = 2000
    # Simulation: Sales drain stock, Restock happens when low
    for sales in df['y']:
        current_stock -= sales
        if current_stock < 600: # Reorder Point
            current_stock += 2500 
        inventory.append(max(0, current_stock))
    df['inventory_level'] = inventory
    
    # --- FEATURE 4: GROWTH SIMULATION (A/B Testing) ---
    df['experiment_group'] = np.random.choice(['Control', 'Variant'], size=len(df))
    # Variant group gets a slight artificial sales boost for the demo
    is_variant = df['experiment_group'] == 'Variant'
    df.loc[is_variant, 'y'] = df.loc[is_variant, 'y'] * 1.05 
    
    df['visitors'] = (df['y'] * 1.5).astype(int) 
    df['conversions'] = np.where(df['y'] > 0, 1, 0)

    # Save only the last 2 years for performance
    cutoff_date = target_date - timedelta(days=730)
    df = df[df['ds'] > cutoff_date]
    
    df.to_csv('platform_data.csv', index=False)
    print(f"✅ ETL Complete. Hybrid Data with Financials saved to 'platform_data.csv'")

if __name__ == "__main__":
    process_real_data()