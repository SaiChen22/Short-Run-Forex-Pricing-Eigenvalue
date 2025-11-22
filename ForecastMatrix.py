"""
Forecast Matrix
The file is a function 

Inputs:
1) Number of currency pairs (n)
2) A list of (n^2 - n) length of currency pairings such that there are n pairs {{1,2},{3,4},...,{2n-1,2n} that represents the currency spot price matrix
-The list must have currency pairings in order

Returns:
1)An nxn matrix that represents the forecast spot matrix

"""

import numpy as np

np.set_printoptions(suppress=True, precision = 5)

def ForecastMatrix(n, spot_list):


    #create an identity matrix
    market_matrix = np.eye(n)
    forecast_matrix = np.eye(n)

    #fill off diagonal values in order from spot_list
    off_diagonal = market_matrix == 0
    market_matrix[off_diagonal] = spot_list[:off_diagonal.sum()] 

    #transpose market matrix
    market_matrix_transpose = market_matrix.transpose()

    #get eigenvectors and eigenvalues from market_matrix_transpose
    eigenvalues, eigenvectors = np.linalg.eig(market_matrix_transpose)

    #get largest eigenvector
    principle_eigenvalue = max(eigenvalues)
    principle_eigenvector = eigenvectors[:,np.argmax(eigenvalues)]

    #create forecast matrix
    for i in range(principle_eigenvector.shape[0]):
        for j in range(principle_eigenvector.shape[0]):
            forecast_matrix[i,j] = principle_eigenvector[j]/principle_eigenvector[i]

    return forecast_matrix

print(ForecastMatrix(2,[0.8659,1.1549]))