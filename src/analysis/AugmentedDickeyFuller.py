"""
Script to perform the Augmented Dickey-Fuller (ADF) test for stationarity
on FX spot price data, with the maximum number of lags set to 1.

The test uses AIC to select the best lag (0 or 1).
"""
import pandas as pd
from statsmodels.tsa.stattools import adfuller
import numpy as np
import warnings

# Suppress warnings that are common when using statsmodels on financial data
warnings.filterwarnings("ignore", category=FutureWarning)

def perform_adf_test_capped_lag(series, pair_name):
    """
    Performs the Augmented Dickey-Fuller test on a single time series.
    The test is constrained to use a maximum of 1 lag (0 or 1).

    Returns a dictionary of results and a stationarity conclusion.
    """
    # Drop any potential NaN values before running the test
    series_clean = series.dropna()

    # Check for sufficient data
    if series_clean.empty or len(series_clean) < 5: 
        return {
            'Pair': pair_name, 
            'Test Statistic': np.nan, 
            'P-value': np.nan, 
            '5% Critical Value': np.nan, 
            'Lags Used': np.nan, 
            'Conclusion': 'Insufficient Data'
        }
    
    # Run the ADF test: maxlag=1 forces AIC to choose between 0 and 1
    # 'c' for constant, autolag='AIC' for automatic selection (between 0 and 1)
    result = adfuller(series_clean, regression='c', maxlag=1, autolag='AIC')
    
    test_statistic = result[0]
    p_value = result[1]
    crit_5_percent = result[4]['5%']
    lags_used = result[2] 

    # Interpretation: Reject H0 (Stationary) if P-value <= 0.05 AND Test Statistic < 5% Critical Value
    if p_value <= 0.05 and test_statistic < crit_5_percent:
        conclusion = 'Stationary (Reject H0)'
    else:
        conclusion = 'Non-Stationary (Fail to Reject H0)'

    return {
        'Pair': pair_name, 
        'Test Statistic': round(test_statistic, 4), 
        'P-value': round(p_value, 4), 
        '5% Critical Value': round(crit_5_percent, 4),
        'Lags Used': lags_used,
        'Conclusion': conclusion
    }

def adf_test_all_pairs_capped(file_path, date_column='Date'):
    """
    Loads FX data from CSV, iterates through all currency pairs, 
    and performs the ADF test with max_lag=1 on each series.
    """ print(f"Loading data from: {file_path}")
    try:
        # Load data, assuming the first column is the date index
        df = pd.read_csv(file_path, index_col=date_column)
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        return None

    all_results = []
    
    print(f"Starting ADF test with Lags Capped at 1 for {len(df.columns)} currency pairs...")
    
    # Iterate over all columns (currency pairs)
    for pair_name in df.columns:
        series = df[pair_name]
        result = perform_adf_test_capped_lag(series, pair_name)
        all_results.append(result)

    # Convert results list to DataFrame
    results_df = pd.DataFrame(all_results)
    
    # Save the results to a new CSV file
    output_filename = 'adf_test_results_capped.csv'
    results_df.to_csv(output_filename, index=False)
    
    print("\n--- ADF Analysis with Lags Capped Complete ---")
    print(f"Results saved to: {output_filename}")
    
    return results_df

# Example Usage (replace 'yfinance_spot_data.csv' with your actual file name if different)
if __name__ == "__main__":
    csv_file_path = "yfinance_spot_data.csv"
    results_df_capped = adf_test_all_pairs_capped(csv_file_path)
    if results_df_capped is not None:
        # Display a summary of the new lag distribution and results
        lag_summary = results_df_capped['Lags Used'].value_counts().sort_index()
        
        print("\nDistribution of Lags Used (Capped at 1):")
        print(lag_summary.to_markdown(numalign="left", stralign="left"))
        
        print("\nHead of New ADF Test Results:")
        print(results_df_capped[['Pair', 'Lags Used', 'P-value', 'Conclusion']].head(10).to_markdown(index=False))
