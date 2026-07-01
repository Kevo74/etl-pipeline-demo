import json

def load_data(rows, output_file):
    """
    Loads data into a JSON file.

    Args:
        rows (list): The list of dictionaries to be loaded.
        output_file (str): The path to the output JSON file.
    """
    with open(output_file, 'w') as f:
        json.dump(rows, f, indent=2)