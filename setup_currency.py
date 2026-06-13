import os

folders = [
    "currency_tracker/data",
    "currency_tracker/logs"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

files = [
    "currency_tracker/main.py",
    "currency_tracker/fetcher.py",
    "currency_tracker/transformer.py",
    "currency_tracker/storage.py",
    "currency_tracker/config.json"
]

for file in files:
    open(file, 'w').close()

print("Done!")