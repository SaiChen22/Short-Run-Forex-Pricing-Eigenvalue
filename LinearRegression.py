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
import numpy as np
from sklearn.linear_model import LinearRegression

np.set_printoptions(suppress=True, precision=5)

# ---------- Your existing functions ----------

def MarketMatrix(n, spot_list):
    # create an identity matrix
    market_matrix = np.eye(n)

    # fill off diagonal values in order from spot_list
    off_diagonal = market_matrix == 0
    market_matrix[off_diagonal] = spot_list[:off_diagonal.sum()]

    return market_matrix


def ForecastMatrix(n, spot_list):
    # create an identity matrix
    market_matrix = np.eye(n)
    forecast_matrix = np.eye(n)

    # fill off diagonal values in order from spot_list
    off_diagonal = market_matrix == 0
    market_matrix[off_diagonal] = spot_list[:off_diagonal.sum()]

    # transpose market matrix
    market_matrix_transpose = market_matrix.transpose()

    # get eigenvectors and eigenvalues from market_matrix_transpose
    eigenvalues, eigenvectors = np.linalg.eig(market_matrix_transpose)

    # get largest eigenvector
    principle_eigenvalue = max(eigenvalues)
    principle_eigenvector = eigenvectors[:, np.argmax(eigenvalues)]

    # create forecast matrix M*
    for i in range(principle_eigenvector.shape[0]):
        for j in range(principle_eigenvector.shape[0]):
            forecast_matrix[i, j] = principle_eigenvector[j] / principle_eigenvector[i]

    return forecast_matrix

# ---------- Regression pipeline ----------

def build_matrices_over_time(n, all_spot_lists):
    """
    all_spot_lists: list of 1D arrays/lists, one spot_list per time t
    Returns:
        market_matrices:  list of M_t
        forecast_matrices: list of M*_t
    """
    market_matrices = []
    forecast_matrices = []

    for spot_list in all_spot_lists:
        spot_arr = np.array(spot_list, dtype=float)
        M = MarketMatrix(n, spot_arr)
        F = ForecastMatrix(n, spot_arr)
        market_matrices.append(M)
        forecast_matrices.append(F)

    return market_matrices, forecast_matrices


def prepare_regression_data_for_pair(market_matrices, forecast_matrices, i, j):
    """
    For a given currency pair (i, j), build:
      X = mispricing_t  = (M_t / M*_t - 1)
      y = next-day return = S_{t+1} - S_t

    Returns:
      X: shape (T-1, 1)
      y: shape (T-1,)
    """
    actual_rates = []
    fair_rates = []

    # extract time series for this pair
    for M, F in zip(market_matrices, forecast_matrices):
        actual_rates.append(M[i, j])   # S_t
        fair_rates.append(F[i, j])     # S*_t

    actual_rates = np.array(actual_rates, dtype=float)
    fair_rates = np.array(fair_rates, dtype=float)

    # mispricing at time t (we use up to T-1)
    mispricing = actual_rates[:-1] / fair_rates[:-1] - 1.0

    # next-day return from t -> t+1
    returns = actual_rates[1:] - actual_rates[:-1]

    # reshape X for sklearn
    X = mispricing.reshape(-1, 1)
    y = returns

    return X, y, actual_rates, fair_rates


def run_linear_regression(X, y):
    """
    Fit a simple linear regression: y = beta0 + beta1 * X
    """
    model = LinearRegression()
    model.fit(X, y)

    beta0 = model.intercept_
    beta1 = model.coef_[0]
    r2 = model.score(X, y)  # R-squared

    print("Linear Regression Results")
    print("------------------------")
    print(f"beta0 (intercept): {beta0:.6f}")
    print(f"beta1 (slope)    : {beta1:.6f}")
    print(f"R^2              : {r2:.4f}")

    return model


# ---------- OPTIONAL: Turn regression output into up/down and confusion matrix ----------

def confusion_from_regression_model(model, X, y):
    """
    Use the fitted regression model to predict returns,
    turn them into up/down, and compare to actual.
    """
    # predicted next-day returns
    y_pred = model.predict(X)

    # directions: up if >0, else down
    pred_dir = np.where(y_pred > 0, "up", "down")
    actual_dir = np.where(y > 0, "up", "down")

    TP = TN = FP = FN = 0
    for p, a in zip(pred_dir, actual_dir):
        if p == "up" and a == "up":
            TP += 1
        elif p == "down" and a == "down":
            TN += 1
        elif p == "up" and a == "down":
            FP += 1
        elif p == "down" and a == "up":
            FN += 1

    total = TP + TN + FP + FN
    accuracy = (TP + TN) / total if total > 0 else float("nan")

    print("\nConfusion Matrix (from regression directions)")
    print("                 Predicted Up   Predicted Down")
    print(f"Actual Up    ->     {TP:3d}              {FN:3d}")
    print(f"Actual Down  ->     {FP:3d}              {TN:3d}")
    print(f"Accuracy: {accuracy:.3f}")

    return {"TP": TP, "TN": TN, "FP": FP, "FN": FN, "accuracy": accuracy}


# ---------- Example usage skeleton ----------

if __name__ == "__main__":
    # 1. You need to build `all_spot_lists` from your dataset.
    #    Each element should be the spot_list for ONE time t, in the same order your MarketMatrix expects.
    #
    # Example dummy data (replace this with your real data):
    # Suppose n = 3 (3 currencies), so off-diagonal entries = 6 per matrix.
    # We create 5 days of fake spot_lists just as a placeholder.
    n = 3
    all_spot_lists = [
        [1.1, 150, 0.9, 140, 0.0065, 0.007],   # day 0
        [1.12, 148, 0.89, 138, 0.0067, 0.0072],# day 1
        [1.11, 149, 0.91, 139, 0.0066, 0.0071],# day 2
        [1.10, 151, 0.92, 141, 0.0064, 0.0069],# day 3
        [1.09, 152, 0.93, 142, 0.0063, 0.0068] # day 4
    ]

    # 2. Build M_t and M*_t over time
    market_matrices, forecast_matrices = build_matrices_over_time(n, all_spot_lists)

    # 3. Choose a currency pair (i, j) you care about.
    #    For example, (0,1) might be Currency0 -> Currency1
    i, j = 0, 1

    # 4. Prepare regression data
    X, y, actual_rates, fair_rates = prepare_regression_data_for_pair(
        market_matrices, forecast_matrices, i, j
    )

    # 5. Run linear regression on (mispricing -> next-day return)
    model = run_linear_regression(X, y)

    # 6. (Optional) Evaluate as up/down via confusion matrix
    confusion_from_regression_model(model, X, y)
