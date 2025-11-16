"""
This file manipulates the spot market data into a csv file that summarizes the spot market price and eigenvector scaling currency pairs and uses ForecastMatrix and Market Matrix

Inputs:
1) Market price data (nxn)
2) Forecast Matrix.py
3) Market matrix.py
4) Number of periods in data 

Output:
1) CSV file containing - 
    a) The period (t)
    b) The date (with set interval difference T/t)
    c) Spot Market Price
    d) Eigenvector scaled price
    e) Price movement from t to t+1
    f) Central tendency relationship holds (0 or 1)

"""

"""imports"""


"""Defined Values"""
#number of periods


"""Iterate through values"""

#Get CSV file


#Iterate through file using Market Matrix & Forecast Matrix



"""Caclculate difference & Forecast difference"""



"""Add central tendency indicator"""



"""Export file"""

