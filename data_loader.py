import yfinance as yf
import pandas as pd


def load_data(ticker, start, end):
    df = yf.download(ticker, start=start, end=end, progress=False)

    if df.empty:
        return df

    df = df[["Open", "High", "Low", "Close", "Volume"]]
    df.dropna(inplace=True)
    return df