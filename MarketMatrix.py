"""
Market Matrix

Inputs:
1) Number of currency pairs (n)
2) A list of (n^2 - n) length of currency pairings such that there are n pairs {{1,2},{3,4},...,{2n-1,2n} that represents the currency spot price matrix
-The list must have currency pairings in order

Returns:
1)An nxn matrix that represents the spot market matrix

"""

import numpy as np

np.set_printoptions(suppress=True, precision = 5)

def ForecastMatrix(n, spot_list):


    #create an identity matrix
    market_matrix = np.eye(n)

    #fill off diagonal values in order from spot_list
    off_diagonal = market_matrix == 0
    market_matrix[off_diagonal] = spot_list[:off_diagonal.sum()]

    return  market_matrix

print(ForecastMatrix(3,[5,2,3,4,5,2]))