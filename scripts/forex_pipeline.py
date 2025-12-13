"""
Forex Analysis Pipeline

Complete end-to-end pipeline that orchestrates existing modules.
Just input start and end dates to run the entire analysis workflow.

Usage:
    python forex_pipeline.py --start 2023-01-02 --end 2025-01-02
    
Or import as a module:
    from forex_pipeline import run_pipeline
    run_pipeline('2023-01-02', '2025-01-02')
"""

import os
import sys
import argparse
from datetime import datetime

# Import existing modules
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.data.yfinance_spot_data import download_forex_data
from src.analysis.summary_for_all_pairs import summary_for_all_pairs

def run_pipeline(start_date, end_date, data_file='data/yfinance_spot_data.csv'):
    """
    Complete forex analysis pipeline.
    
    Parameters:
    -----------
    start_date : str
        Start date in format 'YYYY-MM-DD'
    end_date : str
        End date in format 'YYYY-MM-DD'
    data_file : str, optional
        CSV filename for forex data (default: 'yfinance_spot_data.csv')
    
    Returns:
    --------
    dict
        Results from each pipeline step
    """
    
    print("="*70)
    print("FOREX EIGENVALUE PRICING ANALYSIS PIPELINE")
    print("="*70)
    print(f"Period: {start_date} to {end_date}")
    print("="*70)
    
    results = {}
    
    # Step 1: Download data
    print("\n[1/4] Downloading forex data...")
    try:
        forex_data = download_forex_data(start=start_date, end=end_date, output_file=data_file)
        results['forex_data'] = forex_data
        print(f"✓ Downloaded {len(forex_data)} days of data")
    except Exception as e:
        print(f"✗ Error: {e}")
        return results
    
    # Step 2: Generate summaries
    print("\n[2/4] Generating summary tables...")
    try:
        all_summaries = summary_for_all_pairs(data_file)
        results['summaries'] = all_summaries
        print(f"✓ Generated {len(all_summaries)} pair summaries")
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return results
    
    # Step 3: Calculate hit rates
    print("\n[3/4] Calculating hit rates...")
    try:
        original_dir = os.getcwd()
        results_dir = os.path.join(original_dir, 'results')
        sys.path.insert(0, results_dir)
        from hit_rate import calculate_hit_rate
        
        os.chdir(results_dir)
        
        hit_rate_df, overall_hit_rate = calculate_hit_rate()
        results['hit_rate_df'] = hit_rate_df
        results['overall_hit_rate'] = overall_hit_rate
        
        os.chdir(original_dir)
        print(f"✓ Overall hit rate: {overall_hit_rate:.2f}%")
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        os.chdir(original_dir)
        return results
    
    # Step 4: Generate visualizations
    print("\n[4/4] Creating visualizations...")
    try:
        from results.visualize_hit_rate import visualize_hit_rates
        
        os.chdir(results_dir)
        visualize_hit_rates(start_date=start_date, end_date=end_date)
        os.chdir(original_dir)
        
        print("✓ Visualizations saved")
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        os.chdir(original_dir)
        return results
    
    # Summary
    print("\n" + "="*70)
    print("PIPELINE COMPLETED!")
    print("="*70)
    print(f"Overall Hit Rate: {overall_hit_rate:.2f}%")
    print(f"Pairs Analyzed: {len(all_summaries)}")
    print(f"Trading Days: {len(forex_data)}")
    print("="*70)
    print("\nOutput files:")
    print(f"  - {data_file}")
    print(f"  - summary_outputs/*.csv")
    print(f"  - results/hit_rate_results.csv")
    print(f"  - results/hit_rate_visualization.png")
    print("="*70)
    
    return results

def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(
        description='Run forex eigenvalue pricing analysis pipeline'
    )
    parser.add_argument('--start', type=str, required=True,
                       help='Start date (YYYY-MM-DD)')
    parser.add_argument('--end', type=str, required=True,
                       help='End date (YYYY-MM-DD)')
    parser.add_argument('--output', type=str, default='data/yfinance_spot_data.csv',
                       help='Output filename (default: data/yfinance_spot_data.csv)')
    
    args = parser.parse_args()
    
    # Validate dates
    try:
        datetime.strptime(args.start, '%Y-%m-%d')
        datetime.strptime(args.end, '%Y-%m-%d')
    except ValueError:
        print("Error: Dates must be in YYYY-MM-DD format")
        sys.exit(1)
    
    # Run pipeline
    run_pipeline(args.start, args.end, args.output)

if __name__ == "__main__":
    main()
