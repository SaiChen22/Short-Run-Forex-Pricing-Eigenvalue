"""
Generates the summary table for a single currency pair, matching the format in the research paper. Compares predicted vs. actual movement and computes H/NH signals

Inputs:
- dates (list of str): List of time periods

- M_list (list of matrices): each MtM_tMt​

- Mstar_list (list of matrices): each
 
- i (int): row index of currency

- j (int): col index of currency

- pair_name (string): currency pair label (e.g., "CNY/JPY")


Returns:
dates (list of str): Ordered list of dates in the same order as they appear in the CSV.

M_list (list of matrices): Each entry is Mt, the actual market matrix for date t.

Mstar_list (list of matrices): Each entry is M*t, the forecast matrix for date t.

"""

def summary_table_for_pair(dates, M_list, Mstar_list, i, j, pair_name):
    import numpy as np
    import pandas as pd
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
        delta_real = m_t - m_next
        delta_pred = m_star - m_next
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

