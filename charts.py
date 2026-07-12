import yfinance as yf
import plotly.graph_objects as go


def plot_candlestick(symbol):

    df = yf.download(
        symbol,
        period="6mo",
        interval="1d",
        auto_adjust=True,
        progress=False,
        group_by="column",
        multi_level_index=False
    )

    if df.empty:
        raise Exception("No chart data found.")

    # -------------------------
    # EMA
    # -------------------------

    df["EMA20"] = df["Close"].ewm(span=20).mean()
    df["EMA50"] = df["Close"].ewm(span=50).mean()
    df["EMA200"] = df["Close"].ewm(span=200).mean()

    fig = go.Figure()

    # -------------------------
    # Candlestick
    # -------------------------

    fig.add_trace(

        go.Candlestick(

            x=df.index,

            open=df["Open"],

            high=df["High"],

            low=df["Low"],

            close=df["Close"],

            name="Price"

        )

    )

    # -------------------------
    # EMA20
    # -------------------------

    fig.add_trace(

        go.Scatter(

            x=df.index,

            y=df["EMA20"],

            name="EMA20",

            line=dict(width=2)

        )

    )

    # -------------------------
    # EMA50
    # -------------------------

    fig.add_trace(

        go.Scatter(

            x=df.index,

            y=df["EMA50"],

            name="EMA50",

            line=dict(width=2)

        )

    )

    # -------------------------
    # EMA200
    # -------------------------

    fig.add_trace(

        go.Scatter(

            x=df.index,

            y=df["EMA200"],

            name="EMA200",

            line=dict(width=2)

        )

    )

    # -------------------------
    # Layout
    # -------------------------

    fig.update_layout(

        title=f"{symbol} Chart",

        template="plotly_dark",

        height=700,

        xaxis_rangeslider_visible=False,

        hovermode="x unified",

        legend=dict(

            orientation="h",

            yanchor="bottom",

            y=1.02,

            xanchor="right",

            x=1

        )

    )

    return fig