from fetcher import fetch_exchange_rates
from transformer import transform_rates
from storage import save_to_csv
def main():
    print('\n==============================')
    print(' Currency Tracker Running       ')
    print('================================\n')

    raw_data = fetch_exchange_rates()
    clean_row = transform_rates(raw_data)
    save_to_csv(clean_row)
if __name__ == '__main__':
    main()