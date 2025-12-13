"""
Central processor that converts CSV data into full time-series matrices used for prediction. Generates all Market Matrix and Forecast Matrix for every date.

Inputs:
- file_path(string): Path to the CSV file
- n (int): Number of currencies

Returns:
- dates (list of str): Ordered list of dates in the same order as they appear in the CSV.
- M_list (list of matrices): Each entry is Mt, the actual market matrix for date t.
- Mstar_list (list of matrices): Each entry is M*t, the forecast matrix for date t.
"""
def build_matrices_from_csv(file_path, n):
    from src.data.FxCsvLoader import FxCsvLoader
    from src.models.MarketMatrix import MarketMatrix
    from src.models.ForecastMatrix import ForecastMatrix

    # Load data from CSV
    parsed_data = FxCsvLoader(file_path)

    dates = []
    M_list = []
    Mstar_list = []

    for date, spot_list in parsed_data.items():
        dates.append(date)
        M_t = MarketMatrix(n, spot_list)
        Mstar_t = ForecastMatrix(n, spot_list)

        M_list.append(M_t)
        Mstar_list.append(Mstar_t)

    return dates, M_list, Mstar_list
