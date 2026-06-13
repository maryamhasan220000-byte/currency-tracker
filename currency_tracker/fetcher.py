import requests 
import json 
with open('config.json', 'r') as f:
    config = json.load(f)
def fetch_exchange_rates():
    api_key = config["api"]["api_key"]
    base_url = config["api"]["base_url"]
    base_currency = config["api"]["base_currency"]
    url = f"{base_url}/{api_key}/latest/{base_currency}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            print(f'  [ERROR] API return status code:{response.status_code}')
            return None 
        data = response.json()
        if data['result'] != 'success':
            print(f'    [ERROR] API returned error:{data}')
            return None
        print(f'        [FETCH] Success. Rates received')
        return data 
    except requests.exceptions.ConnectionError:
        print("    ERROR no internet connection")
    except requests.exceptions.Timeout:
        print(f'     [ERROR] Request timed out. API too slow')
    except requests.exceptions.RequestException as e:
        print(f'      [ERROR] Something went wrong :{str(e)}')
        return None 
if __name__ == '__main__':
    print("\n--- Testing API Fetch ---")
    data = fetch_exchange_rates()

    if data:
        print(f"\n  Base currency: {data['base_code']}")
        print(f"  Sample rates:")
        for currency in config['currencies_to_track']:
            rate = data['conversion_rates'].get(currency)
            print(f"    1 USD = {rate} {currency}")



