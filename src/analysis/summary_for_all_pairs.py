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
from src.data.FxCsvLoader import FxCsvLoader 
from src.data.CurrencyList import CurrencyList
from src.analysis.summary_table_for_pair import summary_table_for_pair
from src.models.build_matrices_from_csv import build_matrices_from_csv


def summary_for_all_pairs(file_path, save_to_csv=True, output_dir="summary_outputs"):
    """
    Generate summary tables for all currency pairs.
    
    Parameters:
    -----------
    file_path : str
        Path to the CSV file with forex data
    save_to_csv : bool, optional
        Whether to save results to CSV files (default: True)
    output_dir : str, optional
        Directory to save output files (default: "summary_outputs")
    
    Returns:
    --------
    dict
        Dictionary of {pair_name: DataFrame}
    """
    import os
    import glob
    
    #Load data
    parsed_data = FxCsvLoader(file_path)
    dates = list(parsed_data.keys())
    currency_list = CurrencyList(file_path)
    n = len(currency_list)

    #Build matrices
    dates, M_list, Mstar_list = build_matrices_from_csv(file_path, n)

    all_summaries = {}

    #Iterate through all non-diagonal pairs
    for i in range(n):
        for j in range(n):
            if i != j:
                pair_name = f"{currency_list[i]}/{currency_list[j]}"
                summary_df = summary_table_for_pair(dates, M_list, Mstar_list, i, j, pair_name)
                all_summaries[pair_name] = summary_df
    
    # Save to CSV files if requested
    if save_to_csv:
        os.makedirs(output_dir, exist_ok=True)
        
        # Delete all old CSV files from previous run
        old_csv_files = glob.glob(os.path.join(output_dir, "*.csv"))
        for old_file in old_csv_files:
            os.remove(old_file)
        
        # Delete old combined text file if it exists
        combined_output = os.path.join(output_dir, "all_summaries.txt")
        if os.path.exists(combined_output):
            os.remove(combined_output)
        
        # Save each pair's summary to a separate CSV file
        for pair, df in all_summaries.items():
            safe_pair_name = pair.replace("/", "_")
            output_file = os.path.join(output_dir, f"{safe_pair_name}_summary.csv")
            df.to_csv(output_file, index=False)
        
        # Save combined text file
        with open(combined_output, 'w') as f:
            for pair, df in all_summaries.items():
                f.write(f"Summary for {pair}:\n")
                f.write(df.to_string(index=False))
                f.write("\n\n")

    return all_summaries

#Use case example
if __name__ == "__main__":
    file_path = "data/yfinance_spot_data.csv"
    all_summaries = summary_for_all_pairs(file_path, save_to_csv=True)
    print(f"Generated and saved summaries for {len(all_summaries)} currency pairs")

"""
Sample Output:

Summary for AUD/CAD:
   Period t        Date     Pair       M_t      M*_t M_{t+1} - M_t M*_t - M_t H/NH
0         1  2023-01-02  AUD/CAD  0.922070  0.923408      -0.00063   0.000708   NH
1         2  2023-01-03  AUD/CAD  0.922700  0.922923        0.0034   0.003623    H
2         3  2023-01-04  AUD/CAD  0.919300  0.919952      -0.00152  -0.000868    H
3         4  2023-01-05  AUD/CAD  0.920820  0.921129      0.005008   0.005317    H
4         5  2023-01-06  AUD/CAD  0.915812  0.916305     -0.010288  -0.009795    H
5         6  2023-01-09  AUD/CAD  0.926100  0.926221        0.0007   0.000821    H
6         7  2023-01-10  AUD/CAD  0.925400  0.925703      -0.00044  -0.000137    H
7         8  2023-01-11  AUD/CAD  0.925840  0.926219      -0.00203  -0.001651    H
8         9  2023-01-12  AUD/CAD  0.927870  0.928131           n/a        n/a  n/a


Summary for AUD/CHF:
   Period t        Date     Pair       M_t      M*_t M_{t+1} - M_t M*_t - M_t H/NH
0         1  2023-01-02  AUD/CHF  0.630148  0.630542      0.001162   0.001556    H
1         2  2023-01-03  AUD/CHF  0.628986  0.629058     -0.000114  -0.000042    H
2         3  2023-01-04  AUD/CHF  0.629100  0.629735      -0.00572  -0.005085    H
3         4  2023-01-05  AUD/CHF  0.634820  0.635043      0.002543   0.002766    H
4         5  2023-01-06  AUD/CHF  0.632277  0.632542     -0.006623  -0.006358    H
5         6  2023-01-09  AUD/CHF  0.638900  0.638966      0.002489   0.002555    H
6         7  2023-01-10  AUD/CHF  0.636411  0.636575      0.000751   0.000915    H
7         8  2023-01-11  AUD/CHF  0.635660  0.636000     -0.007313  -0.006973    H
8         9  2023-01-12  AUD/CHF  0.642973  0.643365           n/a        n/a  n/a


Summary for AUD/EUR:
   Period t        Date     Pair      M_t      M*_t M_{t+1} - M_t M*_t - M_t H/NH
0         1  2023-01-02  AUD/EUR  0.63644  0.637249      -0.00066   0.000149   NH
1         2  2023-01-03  AUD/EUR  0.63710  0.637417      -0.00053  -0.000213    H
2         3  2023-01-04  AUD/EUR  0.63763  0.637913      -0.00607  -0.005787    H
3         4  2023-01-05  AUD/EUR  0.64370  0.643971       0.00171   0.001981    H
4         5  2023-01-06  AUD/EUR  0.64199  0.642222      -0.00487  -0.004638    H
5         6  2023-01-09  AUD/EUR  0.64686  0.646941       0.00314   0.003221    H
6         7  2023-01-10  AUD/EUR  0.64372  0.643901       0.00186   0.002041    H
7         8  2023-01-11  AUD/EUR  0.64186  0.642049       0.00026   0.000449    H
8         9  2023-01-12  AUD/EUR  0.64160  0.641909           n/a        n/a  n/a


Summary for AUD/GBP:
   Period t        Date     Pair      M_t      M*_t M_{t+1} - M_t M*_t - M_t H/NH
0         1  2023-01-02  AUD/GBP  0.56307  0.573963      -0.00083   0.010063   NH
1         2  2023-01-03  AUD/GBP  0.56390  0.574412       0.00207   0.012582    H
2         3  2023-01-04  AUD/GBP  0.56183  0.572667       -0.0045   0.006337   NH
3         4  2023-01-05  AUD/GBP  0.56633  0.577339      -0.00074   0.010269   NH
4         5  2023-01-06  AUD/GBP  0.56707  0.577753      -0.00184   0.008843   NH
5         6  2023-01-09  AUD/GBP  0.56891  0.579864       0.00201   0.012964    H
6         7  2023-01-10  AUD/GBP  0.56690  0.577900      -0.00017    0.01083   NH
7         8  2023-01-11  AUD/GBP  0.56707  0.577718      -0.00093   0.009718   NH
8         9  2023-01-12  AUD/GBP  0.56800  0.578609           n/a        n/a  n/a



"""