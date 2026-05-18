import time
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mplfinance as mpf
import time
import threading

def DownloadData():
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
    if "Time Series FX (Daily)" in data:
        time_series = data["Time Series FX (Daily)"]
        df = pd.DataFrame.from_dict(time_series, orient='index')
        df.columns = ['Open', 'High', 'Low', 'Close']
        df.index = pd.to_datetime(df.index)
        OutPutPath = from_currency + '_' + to_currency + '_forex_data.csv'
        df.to_csv(OutPutPath)
        print(f"Forex data saved to {OutPutPath}")
        return OutPutPath
    else:
        print("Error: Couldn't fetch data.")
        return None

def LoadData(file_path):
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Unnamed: 0'])
    df = df[['Date', 'Open', 'High', 'Low', 'Close']]
    df = df.sort_values('Date')
    df[['Open', 'High', 'Low', 'Close']] = df[['Open', 'High', 'Low', 'Close']].astype(float)
    return df

def LinePlot(df): 
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Close')
    plt.title('EUR/USD Close Price Over Time')
    plt.xlabel('Date')
    plt.ylabel('Close Price')
    plt.grid(True)
    plt.tight_layout()
    plt.show(block=False)
    plt.close()

def Candle(df): 
    df_candle = df.copy()
    df_candle.set_index('Date', inplace=True)
    df_candle = df_candle[['Open', 'High', 'Low', 'Close']]
    mpf.plot(df_candle, type='candle', style='charles', title='EUR/USD Candlestick Chart',
             ylabel='Price', volume=False, show_nontrading=False)
    df['Volatility'] = df['High'] - df['Low']
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Volatility', color='orange')
    plt.title('EUR/USD Daily Volatility (High - Low)')
    plt.xlabel('Date')
    plt.ylabel('Volatility')
    plt.grid(True)
    plt.tight_layout()
    plt.show(block=False)
    plt.close()

def Distribution(df): 
    plt.figure(figsize=(10, 5))
    sns.histplot(df['Close'], bins=50, kde=True, color='green')
    plt.title('Distribution of EUR/USD Close Prices ')
    plt.xlabel('Close Price')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show(block=False)
    plt.close()

def SMA(df): 
    df['SMA_5'] = df['Close'].rolling(window=5).mean()
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='Date', y='Close', label='Close Price')
    sns.lineplot(data=df, x='Date', y='SMA_5', label='5-day SMA')
    sns.lineplot(data=df, x='Date', y='SMA_20', label='20-day SMA')
    plt.title('EUR/USD Close Price with SMA')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show(block=False)
    plt.close()

def ShowVisualizations(df):
    LinePlot(df)
    Candle(df)
    Distribution(df)
    SMA(df)
    print("All visualizations completed.")

def ShowVisualizations(df):
    def run_with_delay(func, delay):
        time.sleep(delay)
        func(df)

    # Create threads for each visualization, with increasing delay
    threads = [
        threading.Thread(target=run_with_delay, args=(LinePlot, 0)),
        threading.Thread(target=run_with_delay, args=(Candle, 10)),
        threading.Thread(target=run_with_delay, args=(Distribution, 20)),
        threading.Thread(target=run_with_delay, args=(SMA, 30))
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join()

# Main
file = DownloadData()
if file:
    df = LoadData(file)
    ShowVisualizations(df)
