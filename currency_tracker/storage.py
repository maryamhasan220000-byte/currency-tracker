import csv
import os 
import json 
with open('config.json', 'r') as f:
    config = json.load(f)
def save_to_csv(row):
    if row is None:
        print("   STORAGE  no row to save")
        return
    filepath = config['output']['filepath']
    file_exists = os.path.exists(filepath)
    fieldnames = ['date'] + config['currencies_to_track']
    with open(filepath, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
    print(f'     [STORAGE] Row saved to {filepath}')
if __name__ == '__main__':
    print("\n--- Testing Storage ---")

    fake_row = {
        "date": "2025-05-28",
        "EUR": 0.92,
        "GBP": 0.79,
        "INR": 83.4,
        "AED": 3.67,
        "JPY": 149.2,
        "CHF": 0.89,
        "CAD": 1.36
    }

    save_to_csv(fake_row)
    print("  Done. Check your data folder.")

