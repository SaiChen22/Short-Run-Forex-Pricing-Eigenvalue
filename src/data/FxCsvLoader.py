"""
This function is used to parse CSV files containing date and numerical data.
It reads the CSV file, extracts dates and corresponding numerical values, and returns them in a structured format.

Inputs:
1) Path to the CSV file

Returns:
A dictionary where keys are dates (as strings) and values are lists of numerical values corresponding to those dates.

"""
def FxCsvLoader(file_path):
    import csv
    import numpy as np
    parsed_data = {}
    with open(file_path, mode ='r')as file:
        csvFile = csv.reader(file)
        next(csvFile)  # Skip the header row
        for row in csvFile:
            date = row[0]
            # Handle missing/empty values by converting to NaN, then skip rows with NaN
            try:
                values = [float(val) if val.strip() != '' else np.nan for val in row[1:]]
                # Skip rows with any missing data
                if not any(np.isnan(values)):
                    parsed_data[date] = values
            except ValueError:
                # Skip rows with invalid data
                continue
    return parsed_data
