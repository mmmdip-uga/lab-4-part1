import pandas as pd
import numpy as np

# --- Task 1: Loading ---
def load_data(sales_path, products_path):
    """
    Task 1: Load the CSV files.
    
    Args:
        sales_path (str): Path to sales data.
        products_path (str): Path to product data.
        
    Returns:
        tuple: (df_sales, df_products)
    """
    print("--- Task 1: Loading Data ---")
    # TODO: Load the two datasets
    df_sales = None
    df_products = None
    return df_sales, df_products

# --- Task 2: Cleaning ---
def clean_quantity_column(df_sales):
    """
    Task 2: Handle Missing Values.
    
    The 'Quantity' column in sales data has missing values (NaN).
    Fill these NaNs with the integer 1, assuming a single item was sold.
    
    Args:
        df_sales (pd.DataFrame): Raw sales data.
        
    Returns:
        pd.DataFrame: Cleaned sales data.
    """
    print("--- Task 2: Cleaning Data ---")
    # TODO: Fill NaNs in 'Quantity' with 1
    return df_sales

# --- Task 3: Merging ---
def merge_datasets(df_sales, df_products):
    """
    Task 3: Merge Sales and Products.
    
    Perform an INNER JOIN using 'ProductID' as the key.
    This attaches product details (Name, Price, Category) to the transaction.
    
    Args:
        df_sales (pd.DataFrame): Cleaned sales data.
        df_products (pd.DataFrame): Product metadata.
        
    Returns:
        pd.DataFrame: Merged DataFrame.
    """
    print("--- Task 3: Merging Datasets ---")
    # TODO: Merge the datasets
    merged_df = None
    return merged_df

# --- Task 4: Basic Feature Engineering ---
def calculate_gross_revenue(df):
    """
    Task 4: Calculate Gross Revenue.
    
    Create a new column 'GrossRevenue'.
    Formula: Quantity * Price
    
    Args:
        df (pd.DataFrame): Merged data.
        
    Returns:
        pd.DataFrame: Data with 'GrossRevenue'.
    """
    print("--- Task 4: Calculating Gross Revenue ---")
    # TODO: Calculate GrossRevenue
    return df

# --- Task 5: Advanced Feature Engineering (Logic) ---
def apply_bulk_discount(df):
    """
    Task 5: Apply Bulk Discounts.
    
    Create a new column 'NetRevenue'.
    Logic: 
    - If Quantity >= 2, apply a 10% discount to GrossRevenue.
      (NetRevenue = GrossRevenue * 0.9)
    - Otherwise, NetRevenue = GrossRevenue.
    
    Hint: You can use np.where() or a simple function with .apply().
    
    Args:
        df (pd.DataFrame): Data with GrossRevenue.
        
    Returns:
        pd.DataFrame: Data with 'NetRevenue'.
    """
    print("--- Task 5: Applying Discounts ---")
    # TODO: Calculate NetRevenue based on the condition
    return df

# --- Task 6: Date Manipulation ---
def extract_month_name(df):
    """
    Task 6: Extract Month Name.
    
    The 'Date' column is currently a string or datetime.
    Ensure it is a datetime object, then extract the Month Name (e.g., 'January')
    into a new column called 'Month'.
    
    Args:
        df (pd.DataFrame): The main dataframe.
        
    Returns:
        pd.DataFrame: Data with 'Month' column.
    """
    print("--- Task 6: Extracting Month ---")
    # TODO: Convert 'Date' to datetime if necessary
    # TODO: Create 'Month' column
    return df

# --- Task 7: Filtering ---
def filter_by_category(df, category_name):
    """
    Task 7: Filter by Category.
    
    Create a subset of the data that only contains records 
    where the 'Category' column matches the category_name.
    
    Args:
        df (pd.DataFrame): The main dataframe.
        category_name (str): The category to filter for (e.g., 'Electronics').
        
    Returns:
        pd.DataFrame: The filtered subset.
    """
    print(f"--- Task 7: Filtering for {category_name} ---")
    # TODO: Filter the dataframe
    subset = None
    return subset

# --- Task 8: Aggregation (Without GroupBy) ---
def calculate_total_sales(df):
    """
    Task 8: Calculate Total Sales.
    
    Calculate the sum of 'NetRevenue' for the provided dataframe.
    
    Args:
        df (pd.DataFrame): A dataframe (could be the full set or a subset).
        
    Returns:
        float: The total sum of NetRevenue.
    """
    print("--- Task 8: Calculating Total Sales ---")
    # TODO: Sum the NetRevenue column
    total = 0.0
    return total

# --- Task 9: Outlier Detection ---
def find_high_value_outliers(df):
    """
    Task 9: Find High Value Outliers.
    
    Identify transactions where 'NetRevenue' is exceptionally high.
    Criterion: NetRevenue > (Mean + 2 * StdDev).
    
    Args:
        df (pd.DataFrame): The main dataframe.
        
    Returns:
        pd.DataFrame: A dataframe containing only the outliers.
    """
    print("--- Task 9: Detecting Outliers ---")
    # TODO: Calculate Mean and StdDev of NetRevenue
    # TODO: Filter rows where NetRevenue > Mean + 2*StdDev
    outliers = None
    return outliers

# --- Task 10: Export ---
def export_results(df, filename):
    """
    Task 10: Export Data.
    
    Save the provided dataframe to a CSV file without the index.
    
    Args:
        df (pd.DataFrame): The dataframe to export.
        filename (str): Output filename.
    """
    print("--- Task 10: Exporting ---")
    if df is not None:
        # TODO: Export to CSV
        print(f"Saved to {filename}")
    else:
        print("Nothing to save.")

# --- Main Execution Flow ---
def main():
    # 1. Load
    sales, products = load_data('sales_data.csv', 'product_info.csv')
    if sales is None or products is None:
        return

    # 2. Clean
    sales_clean = clean_quantity_column(sales)

    # 3. Merge
    master_df = merge_datasets(sales_clean, products)

    # 4. Gross Revenue
    master_df = calculate_gross_revenue(master_df)

    # 5. Discount Logic
    master_df = apply_bulk_discount(master_df)

    # 6. Date Extractions
    master_df = extract_month_name(master_df)
    
    # Show snapshot
    print("\nSnapshot of processed data:")
    print(master_df.head())

    # 7 & 8. Category Analysis (Electronics)
    electronics_df = filter_by_category(master_df, 'Electronics')
    elec_total = calculate_total_sales(electronics_df)
    print(f"\nTotal Revenue for Electronics: ${elec_total:.2f}")

    # 9. Outlier Analysis
    outliers = find_high_value_outliers(master_df)
    if outliers is not None:
        print(f"\nFound {len(outliers)} outliers.")
        print(outliers[['Date', 'ProductName', 'NetRevenue']])
        
        # 10. Export
        export_results(outliers, 'outliers_report.csv')

if __name__ == "__main__":
    main()