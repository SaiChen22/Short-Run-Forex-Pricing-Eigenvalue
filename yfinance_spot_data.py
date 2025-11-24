import pandas as pd
import yfinance as yf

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
forex_data = yf.download(forex_currency_list, start  = '2023-01-02', end = '2025-01-02')

# export the data
forex_data_close = round(forex_data['Close'], 6)
forex_data_close = forex_data_close.rename(columns = lambda x: str(x)[:-2])#forex_data_close.set_axis(forex_currency_list_altered, axis = 1) #Only include six letter currency exchange name
forex_data_close.to_csv("yfinance_spot_data.csv", index = True)