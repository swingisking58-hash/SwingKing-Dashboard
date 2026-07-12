import yfinance as yf
import pandas as pd


def get_data(symbol):

    try:

        df = yf.download(
            symbol,
            period="2y",
            interval="1d",
            auto_adjust=True,
            progress=False,
            multi_level_index=False
        )

        if df.empty:
            print(f"{symbol} : No data found")
            return None

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        required = ["Open", "High", "Low", "Close", "Volume"]

        for col in required:
            if col not in df.columns:
                return None

        df = df[required]
        df.dropna(inplace=True)

        if len(df) < 200:
            return None

        return df

    except Exception as e:

        print(f"{symbol} : {e}")
        return None