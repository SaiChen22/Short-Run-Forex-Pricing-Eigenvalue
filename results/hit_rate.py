"""
Hit Rate Calculator

This script calculates the hit rate (percentage of correct predictions) from all
the summary CSV files in the summary_outputs directory.

Hit rate = (Number of 'H') / (Number of 'H' + Number of 'NH') * 100%

Output:
- Hit rate for each currency pair
- Overall hit rate across all pairs
- Results saved to hit_rate_results.csv
"""

import pandas as pd
import os
import glob

def calculate_hit_rate():
    # Path to summary outputs
    summary_dir = "../summary_outputs"
    csv_files = glob.glob(os.path.join(summary_dir, "*_summary.csv"))
    
    if not csv_files:
        print(f"No CSV files found in {summary_dir}")
        return
    
    results = []
    total_hits = 0
    total_valid = 0
    
    print("Calculating hit rates...\n")
    print(f"{'Pair':<12} {'Hits':<6} {'Total':<6} {'Hit Rate':<10}")
    print("-" * 40)
    
    for csv_file in sorted(csv_files):
        # Read the CSV
        df = pd.read_csv(csv_file)
        
        # Extract pair name from filename
        filename = os.path.basename(csv_file)
        pair_name = filename.replace("_summary.csv", "").replace("_", "/")
        
        # Count H and NH (exclude n/a)
        h_count = (df['H/NH'] == 'H').sum()
        nh_count = (df['H/NH'] == 'NH').sum()
        total_count = h_count + nh_count
        
        if total_count > 0:
            hit_rate = (h_count / total_count) * 100
        else:
            hit_rate = 0
        
        # Store results
        results.append({
            'Pair': pair_name,
            'Hits': h_count,
            'Non-Hits': nh_count,
            'Total': total_count,
            'Hit Rate (%)': round(hit_rate, 2)
        })
        
        # Update totals
        total_hits += h_count
        total_valid += total_count
        
        print(f"{pair_name:<12} {h_count:<6} {total_count:<6} {hit_rate:>6.2f}%")
    
    # Calculate overall hit rate
    if total_valid > 0:
        overall_hit_rate = (total_hits / total_valid) * 100
    else:
        overall_hit_rate = 0
    
    print("-" * 40)
    print(f"{'OVERALL':<12} {total_hits:<6} {total_valid:<6} {overall_hit_rate:>6.2f}%")
    print()
    
    # Save to CSV
    results_df = pd.DataFrame(results)
    output_file = "hit_rate_results.csv"
    results_df.to_csv(output_file, index=False)
    print(f"Results saved to {output_file}")
    
    # Add overall summary
    with open(output_file, 'a') as f:
        f.write(f"\nOVERALL,{total_hits},{total_valid - total_hits},{total_valid},{round(overall_hit_rate, 2)}\n")
    
    return results_df, overall_hit_rate

