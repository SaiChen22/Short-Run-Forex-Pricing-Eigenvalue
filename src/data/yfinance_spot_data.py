import pandas as pd
import yfinance as yf

def download_forex_data(start, end, output_file="yfinance_spot_data.csv"):
    """
    Download forex spot data from Yahoo Finance for 7 major currencies.
    
    Parameters:
    -----------
    start : str
        Start date in format 'YYYY-MM-DD'
    end : str
        End date in format 'YYYY-MM-DD'
    output_file : str, optional
        Output CSV filename (default: "yfinance_spot_data.csv")
    
    Returns:
    --------
    pandas.DataFrame
        DataFrame with forex close prices
    """
    # this is 7 currency pairs (AUD,CAD,CHF,EUR,GBP,JPY,USD), because we don't care about same currency ratios we have 42 pairs
    forex_currency_list = ['AUDCAD=X', 'AUDCHF=X', 'AUDEUR=X', 'AUDGBP=X', 'AUDJPY=X', 'AUDUSD=X',
                           'CADAUD=X', 'CADCHF=X', 'CADEUR=X', 'CADGBP=X', 'CADJPY=X', 'CADUSD=X',
                           'CHFAUD=X', 'CHFCAD=X', 'CHFEUR=X', 'CHFGBP=X', 'CHFJPY=X', 'CHFUSD=X',
                           'EURAUD=X', 'EURCAD=X', 'EURCHF=X', 'EURGBP=X', 'EURJPY=X', 'EURUSD=x',
                           'GBPAUD=X', 'GBPCAD=X', 'GBPCHF=X', 'GBPEUR=X', 'GBPJPY=X', 'GBPUSD=X',
                           'JPYAUD=X', 'JPYCAD=X', 'JPYCHF=X', 'JPYEUR=X', 'JPYGBP=X', 'JPYUSD=X',
                           'USDAUD=X', 'USDCAD=X', 'USDCHF=X', 'USDEUR=X', 'USDGBP=X', 'USDJPY=X'
                           ]

    # download the data
    forex_data = yf.download(forex_currency_list, start=start, end=end)

    # export the data
    forex_data_close = round(forex_data['Close'], 6)
    forex_data_close = forex_data_close.rename(columns = lambda x: str(x)[:-2])  # Only include six letter currency exchange name
    forex_data_close.to_csv(output_file, index=True)
    
    print(f"Data downloaded successfully from {start} to {end}")
    print(f"Saved to {output_file}")
    
    return forex_data_close

if __name__ == "__main__":
    # Example usage
    download_forex_data(start='2023-01-02', end='2025-01-02')