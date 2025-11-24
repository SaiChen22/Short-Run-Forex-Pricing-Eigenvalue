"""
Parses the header or metadata of the CSV file to determine the ordered list of currencies included in the dataset.

Inputs:
file_path (string): Path to the CSV file

Returns:
currency_list(list of str): Ordered list of currency codes used to interpret matrix indices (e.g., ["CNY","HKD","JPY",...]).

"""
def CurrencyList(file_path):
    import csv
    currency_set = set()

    with open(file_path, mode ='r')as file:
        csvFile = csv.reader(file)
        header = next(csvFile)  # Read the header row
        # Assuming the first column is 'Date', extract currency codes from the rest
        for col in header[1:]:           
            currency_set.add(col[:3])  # Extract first currency code
            currency_set.add(col[3:6])  # Extract second currency code

    currency_list = sorted(list(currency_set))  # Sort for consistent ordering
    return currency_list
    
