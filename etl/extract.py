import csv

def extract_csv(file_path):
    """
    Extracts data from a CSV file.

    Args:
        file_path (str): The path to the CSV file.
    """
    with open(file_path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row.append(row)

    ## These changes are done to test Feature Extract step Branch.

    ## This is second change done to test Feature Extract step Branch.
    return row