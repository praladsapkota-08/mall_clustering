import pandas as pd
import os

def load_data(filepath):
    """Loads a CSV file and returns the dataframe."""
    if os.path.exists(filepath):
        print(f"Loading data from {filepath}...")
        return pd.read_csv(filepath)
    else:
        print(f"File not found: {filepath}")
        return None

def main():
    # Example paths
    mall_data_path = 'data/raw/Mall_Customers.csv'
    cc_data_path = 'data/raw/Customer_Data.csv'

    # Load and show summary for Mall Data
    mall_df = load_data(mall_data_path)
    if mall_df is not None:
        print("\nMall Customer Data Summary:")
        print(mall_df.head())
        print(mall_df.describe())
        print("-" * 30)

    # Load and show summary for Credit Card Data
    cc_df = load_data(cc_data_path)
    if cc_df is not None:
        print("\nCredit Card User Data Summary:")
        print(cc_df.head())
        print(cc_df.info())
        print("-" * 30)

if __name__ == "__main__":
    main()
