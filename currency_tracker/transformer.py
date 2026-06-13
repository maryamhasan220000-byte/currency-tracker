import json 
from datetime import datetime
with open('config.json', 'r') as f:
    config = json.load(f)
def transform_rates(raw_data):
    if raw_data is None:
        print(f' [TRANSFORM] there is no data to transform')
        return None 
    today = datetime.now().strftime("%Y-%m-%d")
    currencies = config['currencies_to_track']
    conversion_rates = raw_data['conversion_rates']
    row = {'date': today}
    for currency in currencies:
        rate = conversion_rates.get(currency)
        row[currency] = rate 
    print(f'  [TRANSFORM] row built for {today}')
    return row
if __name__ == '__main__':
    print("\n--- Testing Transformer ---")
    
    # We need some fake raw_data to test with
    fake_data = {
        "result": "success",
        "base_code": "USD",
        "conversion_rates": {
            "EUR": 0.92,
            "GBP": 0.79,
            "INR": 83.4,
            "AED": 3.67,
            "JPY": 149.2,
            "CHF": 0.89,
            "CAD": 1.36
        }
    }
    
    result = transform_rates(fake_data)
    print(f"  Result: {result}")