import ta


def add_indicators(df):

    # EMA
    df["EMA20"] = ta.trend.ema_indicator(
        close=df["Close"],
        window=20
    )

    df["EMA50"] = ta.trend.ema_indicator(
        close=df["Close"],
        window=50
    )

    df["EMA200"] = ta.trend.ema_indicator(
        close=df["Close"],
        window=200
    )

    # RSI
    df["RSI"] = ta.momentum.rsi(
        close=df["Close"],
        window=14
    )

    # MACD
    macd = ta.trend.MACD(
        close=df["Close"]
    )

    df["MACD"] = macd.macd()
    df["MACD_SIGNAL"] = macd.macd_signal()
    df["MACD_HIST"] = macd.macd_diff()

    # Volume SMA
    df["VOL20"] = ta.trend.sma_indicator(
        close=df["Volume"],
        window=20
    )

    # Drop NaN rows
    df = df.dropna()

    return df