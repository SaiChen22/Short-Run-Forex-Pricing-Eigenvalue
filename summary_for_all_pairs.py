"""
Generates summary tables for every non-diagonal currency pair in the dataset. Useful for global analysis and validating model stability across all exchange directions.

Inputs:
- file_path(string): Path to the CSV file

Outputs:
- all_summaries (dict):{
    "CNY/JPY": <DataFrame>,
    "HKD/JPY": <DataFrame>,
    ...


Each DataFrame is one summary table.
"""

def summary_for_all_pairs(file_path):