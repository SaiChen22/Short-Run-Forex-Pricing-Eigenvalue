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
    parsed_data = {}
    with open(file_path, mode ='r')as file:
        csvFile = csv.reader(file)
        next(csvFile)  # Skip the header row
        for row in csvFile:
            date = row[0]
            values = list(map(float, row[1:]))  # Convert string values to float
            parsed_data[date] = values
    return parsed_data
