import requests
import pandas as pd

api_key = 'QB0W1SYXS7HWE95T'
from_currency = 'EUR'
to_currency = 'USD'

url = 'https://www.alphavantage.co/query'
params = {
    'function': 'FX_DAILY',
    'from_symbol': from_currency,
    'to_symbol': to_currency,
    'apikey': api_key,
    'outputsize': 'full'
}

response = requests.get(url, params=params)
data = response.json()
# print(data)  # inspect response

if "Time Series FX (Daily)" in data:
    time_series = data["Time Series FX (Daily)"]
    df = pd.DataFrame.from_dict(time_series, orient='index')
    df.columns = ['Open', 'High', 'Low', 'Close']
    df.index = pd.to_datetime(df.index)
    df.to_csv(f'{from_currency}_{to_currency}_forex_data.csv')
    print(f"Forex data saved to {from_currency}_{to_currency}_forex_data.csv")
else:
    print("Error: Couldn't fetch data. Check your API key or symbol.")
    # print(data)  # print error details