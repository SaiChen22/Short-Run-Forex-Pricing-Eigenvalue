import numpy as np
import pandas as pd
import yfinance as yf

# this is 7 currency pairs (AUD,CAD,CHF,EUR,GBP,JPY,USD), because we don't care about same currency ratios we have 42 pairs
forex_currency_list = ['AUDCAD=X', 'AUDCHF=X', 'AUDEUR=X', 'AUDGBP=X', 'AUDJPY=X', 'AUDUSD=X',
    'CADAUD=x', 'CADCHF=x', 'CADEUR=x', 'CADGBP=x', 'CADJPY=x', 'CADUSD=x',
    'CHFAUD=x', 'CHFCAD=x', 'CHFEUR=x', 'CHFGBP=x', 'CHFJPY=x', 'CHFUSD=x',
    'EURAUD=x', 'EURCAD=x', 'EURCHF=x', 'EURGBP=x', 'EURJPY=x', 'EURUSD=x',
    'GBPAUD=x', 'GBPCAD=x', 'GBPCHF=x', 'GBPEUR=x', 'GBPJPY=x', 'GBPUSD=x',
    'JPYAUD=x', 'JPYCAD=x', 'JPYCHF=x', 'JPYEUR=x', 'JPYGBP=x', 'JPYUSD=x',
    'USDAUD=x', 'USDCAD=x', 'USDCHF=x', 'USDEUR=x', 'USDEUR=x', 'USDJPY=x']

# download the data
forex_data = yf.download(forex_currency_list, start  = '2023-01-02', end = '2025-01-02')

# export the data
forex_data_close = round(forex_data['Close'], 6)
forex_data_close.to_csv("yfinance_spot_data.csv", index = True)