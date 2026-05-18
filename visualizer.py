import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import mplfinance as mpf

df = pd.read_csv("EUR_USD_forex_data.csv")
df['Date'] = pd.to_datetime(df['Unnamed: 0'])


plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Date', y='Close')
plt.title('EUR/USD Close Price Over Time')
plt.xlabel('Date')
plt.ylabel('Close Price')
plt.grid(True)
plt.tight_layout()
plt.show()


# Make sure index is datetime
df_candle = df.copy()
df_candle.set_index('Date', inplace=True)

# Only keep OHLC columns
df_candle = df_candle[['Open', 'High', 'Low', 'Close']]

# Plot candlestick chart
mpf.plot(df_candle, type='candle', style='charles', title='EUR/USD Candlestick Chart',
         ylabel='Price', volume=False)
df['Volatility'] = df['High'] - df['Low']

plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Date', y='Volatility', color='orange')
plt.title('EUR/USD Daily Volatility (High - Low)')
plt.xlabel('Date')
plt.ylabel('Volatility')
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
sns.histplot(df['Close'], bins=50, kde=True, color='green')
plt.title('Distribution of EUR/USD Close Prices')
plt.xlabel('Close Price')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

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
plt.show()