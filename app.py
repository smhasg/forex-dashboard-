import os
import time
import requests
import pandas as pd
from datetime import datetime

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

URL = "https://api.exchangerate.host/latest?base=USD&symbols=EUR"

def fetch_rate():
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    return r.json()["rates"]["EUR"]

def save_rate(rate):
    now = datetime.utcnow()
    date_str = now.strftime("%Y-%m-%d")
    timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

    file_path = os.path.join(DATA_DIR, f"forex_{date_str}.csv")

    df = pd.DataFrame([{
        "timestamp": timestamp,
        "USD_EUR": rate
    }])

    df.to_csv(
        file_path,
        mode="a",
        header=not os.path.exists(file_path),
        index=False
    )

    print(f"[OK] {timestamp} -> {rate}")

def run():
    print("[START] Forex downloader service running...")

    while True:
        try:
            rate = fetch_rate()
            save_rate(rate)

        except Exception as e:
            print(f"[ERROR] {e}")

        time.sleep(60)

if __name__ == "__main__":
    run()