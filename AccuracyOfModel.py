import numpy as np
import pandas as pd

def summary_table_for_pair(dates, M_list, Mstar_list, i, j, pair_name):
    
    rows = []
    T = len(dates)

    for t in range(T-1): #Ignore last date since no forecast available
        M_t = M_list[t]
        M_next = M_list[t+1]
        M_star = Mstar_list[t]

        #Actual Fx rates
        m_t = M_t[i,j]
        m_next = M_next[i,j]
        m_star = M_star[i,j]

        #Movement direction
        delta_real = m_next - m_t 
        delta_pred = m_next - m_star 
        hnh = "H" if np.sign(delta_real) == np.sign(delta_pred) else "NH"

        rows.append({
            "Period t": t + 1,
            "Date": dates[t],
            "Pair": pair_name,
            "M_t": round(m_t, 6),
            "M*_t": round(m_star, 6),
            "M_{t+1} - M_t": round(delta_real, 6),
            "M*_t - M_t": round(delta_pred, 6),
            "H/NH": hnh
            })

    #Handle last row (no forecast available)
    rows.append({
        "Period t": T,
        "Date": dates[-1],
        "Pair": pair_name,
        "M_t": round(float(M_list[-1][i, j]), 6),
        "M*_t": round(float(Mstar_list[-1][i, j]), 6),
        "M_{t+1} - M_t": "n/a",
        "M*_t - M_t": "n/a",
        "H/NH": "n/a"
    })

    return pd.DataFrame(rows)
from MarketMatrix import MarketMatrix
from ForecastMatrix import ForecastMatrix
import numpy as np
import pandas as pd



# ---------------------------------------------------
# 3. Count H vs NH and compute hit rate
# ---------------------------------------------------
def hit_rate_from_summary(df, col_name="H/NH"):
    """
    df: DataFrame returned by summary_table_for_pair
    returns: (hit_rate, n_H, n_NH, n_total_valid)
    """
    s = df[col_name].astype(str).str.strip().str.upper()

    # Only H or NH are valid outcomes
    valid = s[s.isin(["H", "NH"])]

    n_H = (valid == "H").sum()
    n_NH = (valid == "NH").sum()
    n_total = len(valid)

    hit_rate = n_H / n_total if n_total > 0 else float("nan")
    return hit_rate, n_H, n_NH, n_total

def evaluate_pair(dates, M_list, Mstar_list, i, j, pair_name):
    """
    Builds the summary table and prints directional accuracy for one pair.
    """
    df = summary_table_for_pair(dates, M_list, Mstar_list, i, j, pair_name)
    hit_rate, n_H, n_NH, n_total = hit_rate_from_summary(df)

    print(f"Pair: {pair_name}")
    print(f"H: {n_H}, NH: {n_NH}, Total valid: {n_total}")
    print(f"Directional accuracy (hit rate): {hit_rate:.4f}")
    return df, hit_rate
    # ---------------------------------------------------
# 4. EXAMPLE: how to create M_list and Mstar_list
# ---------------------------------------------------
if __name__ == "__main__":
    # >>> YOU fill these in with your real data <<<

    n = 4  # number of currencies (matrix size)

    # List of dates (length T)
    dates = [
        "01/05/09",
        "01/19/09",
        "02/16/09",
        "03/27/09",
        "05/06/09",
        "06/16/09",
    ]

    # For each date t, you need a spot_list_t that fills the off-diagonal entries
    # of the n x n matrix in row-major order. Example placeholder:
    spot_lists = [
        [...],  # spot rates at date 1
        [...],  # spot rates at date 2
        [...],
        [...],
        [...],
        [...],
    ]

    # Build lists of market and forecast matrices over time
    M_list = [MarketMatrix(n, spots_t) for spots_t in spot_lists]
    Mstar_list = [ForecastMatrix(n, spots_t) for spots_t in spot_lists]

    # Choose which pair (i, j) you want to evaluate
    i, j = 0, 1           # example: row 0, column 1
    pair_name = "C1/C2"   # put your pair label here, e.g. "USD/EUR"

    table, hit_rate = evaluate_pair(dates, M_list, Mstar_list, i, j, pair_name)

    # If you want to inspect the full table:
    print(table)

