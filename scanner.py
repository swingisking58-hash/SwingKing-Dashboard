import pandas as pd
from data_fetch import get_data
from indicators import add_indicators


def scan_stock(symbol):

    try:

        df = get_data(symbol)

        if df is None or df.empty:
            print(f"{symbol} : No data found")
            return None

        df = add_indicators(df)

        last = df.iloc[-1]

        close = float(last["Close"])
        ema20 = float(last["EMA20"])
        ema50 = float(last["EMA50"])
        ema200 = float(last["EMA200"])
        rsi = float(last["RSI"])
        macd = float(last["MACD"])
        signal_line = float(last["MACD_SIGNAL"])

        score = 0

        if ema20 > ema50:
            score += 25

        if ema50 > ema200:
            score += 25

        if 55 <= rsi <= 70:
            score += 20

        if macd > signal_line:
            score += 20

        if close > ema20:
            score += 10

        # BUY / SELL Logic

        if score >= 80:

            signal = "BUY"
            entry = round(close, 2)
            stoploss = round(close * 0.97, 2)
            target1 = round(close * 1.05, 2)
            target2 = round(close * 1.10, 2)

        elif score >= 50:

            signal = "WATCH"
            entry = round(close, 2)
            stoploss = 0
            target1 = 0
            target2 = 0

        else:

            signal = "SELL"
            entry = round(close, 2)
            stoploss = round(close * 1.03, 2)
            target1 = round(close * 0.95, 2)
            target2 = round(close * 0.90, 2)

        return {
            "Stock": symbol,
            "Price": round(close, 2),
            "RSI": round(rsi, 2),
            "Score": score,
            "Signal": signal,
            "Entry": entry,
            "StopLoss": stoploss,
            "Target1": target1,
            "Target2": target2,
        }

    except Exception as e:

        print(f"{symbol} : {e}")
        return None


def scan_watchlist():

    watchlist = pd.read_csv("data/watchlist.csv")

    results = []

    for stock in watchlist["Symbol"]:

        print(f"Scanning : {stock}")

        result = scan_stock(stock)

        if result is not None:
            results.append(result)

    print(f"Total Valid Stocks : {len(results)}")

    return pd.DataFrame(results)