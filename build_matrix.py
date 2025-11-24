def build_matrices_from_csv(file_path, n):
    from FxCsvLoader import FxCsvLoader
    from MarketMatrix import MarketMatrix
    from ForecastMatrix import ForecastMatrix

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