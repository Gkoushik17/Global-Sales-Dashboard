import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def main():
    print("Initializing Data Wrangling Pipeline for Global Sales Dataset...")
    
    # 1. Simulate Loading Raw Data (Usually pd.read_csv)
    # Creating a messy synthetic dataframe to demonstrate cleaning
    print("Loading raw chunked data...")
    dates = pd.date_range(start="2024-01-01", end="2024-12-31", periods=1000)
    raw_data = {
        'Transaction_ID': [f"TRX_{i}" for i in range(1000)],
        'Date': dates,
        'Product_Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Toys', None], size=1000, p=[0.4, 0.3, 0.15, 0.1, 0.05]),
        'Quantity': np.random.randint(-5, 15, size=1000), # Includes negative values (errors/returns)
        'Unit_Price_USD': np.random.uniform(5.50, 1500.00, size=1000),
        'Customer_Country': np.random.choice(['USA', 'UK', 'Germany', 'Japan', 'Brazil', '  '], size=1000, p=[0.4, 0.15, 0.15, 0.15, 0.1, 0.05])
    }
    df = pd.DataFrame(raw_data)
    
    # Inject some NaN values into Unit Price to simulate missing data
    df.loc[np.random.choice(df.index, size=50), 'Unit_Price_USD'] = np.nan
    
    print(f"Original shape: {df.shape}")
    print("Sample of dirty data:")
    print(df.head(3))
    
    # 2. Data Cleaning & Imputation
    print("\n--- Starting Execution of Cleaning Rules ---")
    
    # A. Handle Missing Categories
    print("Forward-filling and replacing missing product categories...")
    df['Product_Category'] = df['Product_Category'].fillna('Uncategorized')
    
    # B. Fix Quantity Anomalies (Remove negatives/zeroes representing bad data)
    print("Filtering invalid transaction quantities (Quantity <= 0)...")
    df = df[df['Quantity'] > 0].copy()
    
    # C. Handle Missing Prices
    print("Imputing missing Unit Prices with Category Medians...")
    df['Unit_Price_USD'] = df.groupby('Product_Category')['Unit_Price_USD'].transform(lambda x: x.fillna(x.median()))
    
    # D. Clean Text Data
    print("Stripping whitespace and fixing country names...")
    df['Customer_Country'] = df['Customer_Country'].str.strip()
    df.loc[df['Customer_Country'] == '', 'Customer_Country'] = 'Unknown'
    
    # 3. Feature Engineering
    print("\n--- Engineering New Analytic Features ---")
    # Total Revenue Calculation
    df['Total_Revenue_USD'] = df['Quantity'] * df['Unit_Price_USD']
    
    # Date Parts extraction for time-series analysis in Power BI
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['DayOfWeek'] = df['Date'].dt.day_name()
    
    # 4. Aggregation for Dashboard Performance
    print("\n--- Creating Aggregated Views for Dashboard ingest ---")
    monthly_sales = df.groupby(['Year', 'Month', 'Product_Category'])['Total_Revenue_USD'].sum().reset_index()
    print("Monthly Sales Extract Shape:", monthly_sales.shape)
    
    print("\nPipeline execution finished successfully.")
    print(f"Final Cleaned Dataset Shape: {df.shape}")
    
    # In a real scenario: df.to_csv('cleaned_sales_data.csv', index=False)
    print("Data ready for import into Power BI / SQL Data Warehouse.")

if __name__ == "__main__":
    main()
