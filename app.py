import streamlit as st
import pandas as pd
import os
from datetime import datetime
from market_status import get_market_status
from styles import load_css

from streamlit_autorefresh import st_autorefresh

from scanner import scan_watchlist
from charts import plot_candlestick

from portfolio import (
    load_portfolio,
    portfolio_summary
)

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="SwingKing Dashboard Pro",
    page_icon="📈",
    layout="wide"
)

st.markdown(
    load_css(),
    unsafe_allow_html=True
)

# ----------------------------------
# AUTO REFRESH
# ----------------------------------

market_open = get_market_status()

if "OPEN" in market_open.upper():

    st_autorefresh(
        interval=60000,
        key="market_refresh"
    )

# ----------------------------------
# HEADER
# ----------------------------------

st.title("📈 SwingKing Dashboard Pro")

st.success(get_market_status())

# ----------------------------------
# SESSION
# ----------------------------------

if "data" not in st.session_state:
    st.session_state.data = None

# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("⚙️ SwingKing Control Panel")

if st.sidebar.button("🔄 Run Scanner", type="primary"):

    with st.spinner("Scanning 200 Stocks... Please Wait..."):

        df = scan_watchlist()

        if df is not None and not df.empty:

            st.session_state.data = df

            st.sidebar.success(f"✅ {len(df)} Stocks Loaded")

        else:

            st.sidebar.error("❌ Scanner returned no data.")

    st.sidebar.success("✅ Scan Completed")

# ----------------------------------
# CHECK DATA
# ----------------------------------

if st.session_state.data is None:

    st.info("Click 🔄 Run Scanner")

    st.stop()

df = st.session_state.data.copy()

# ----------------------------------
# SUMMARY
# ----------------------------------

buy = len(df[df["Signal"] == "BUY"])
watch = len(df[df["Signal"] == "WATCH"])
sell = len(df[df["Signal"] == "SELL"])

c1, c2, c3, c4 = st.columns(4)

c1.metric("🟢 BUY", buy)
c2.metric("🟡 WATCH", watch)
c3.metric("🔴 SELL", sell)
c4.metric("📊 Total", len(df))

st.divider()

# ----------------------------------
# FILTERS
# ----------------------------------

f1, f2, f3 = st.columns(3)

with f1:
    search = st.text_input("🔍 Search Stock")

with f2:
    signal_filter = st.selectbox(
        "Signal",
        [
            "ALL",
            "BUY",
            "WATCH",
            "SELL"
        ]
    )

with f3:
    score_filter = st.slider(
        "Minimum Score",
        0,
        100,
        0
    )

# ----------------------------------
# APPLY FILTERS
# ----------------------------------

view = df.copy()

if search:

    view = view[
        view["Stock"].str.contains(
            search.upper(),
            na=False
        )
    ]

if signal_filter != "ALL":

    view = view[
        view["Signal"] == signal_filter
    ]

view = view[
    view["Score"] >= score_filter
]

view = view.sort_values(
    "Score",
    ascending=False
).reset_index(drop=True)

st.subheader("➕ Add Portfolio Stock")

c1, c2, c3 = st.columns(3)

with c1:
    stock = st.text_input("Stock Symbol")

with c2:
    qty = st.number_input("Quantity", min_value=1, step=1)

with c3:
    buy = st.number_input("Buy Price", min_value=0.0, step=1.0)

if st.button("💾 Add Stock"):

    new = pd.DataFrame([{
        "Stock": stock.upper(),
        "Qty": qty,
        "Buy": buy
    }])

    if os.path.exists("portfolio.csv"):
        old = pd.read_csv("portfolio.csv")
        old = pd.concat([old, new], ignore_index=True)
    else:
        old = new

    old.to_csv("portfolio.csv", index=False)

    st.success("✅ Stock Added")

# ----------------------------------
# PORTFOLIO
# ----------------------------------

st.divider()

st.subheader("💼 Portfolio Tracker")

portfolio = load_portfolio()

summary, investment, current, pnl = portfolio_summary(
    portfolio,
    view
)

pc1, pc2, pc3 = st.columns(3)

pc1.metric(
    "💰 Investment",
    f"₹ {investment:,.2f}"
)

pc2.metric(
    "📈 Current Value",
    f"₹ {current:,.2f}"
)

pc3.metric(
    "💹 Profit / Loss",
    f"₹ {pnl:,.2f}"
)

if not summary.empty:

    st.dataframe(
        summary,
        width="stretch",
        hide_index=True
    )

else:

    st.info("No Portfolio Stocks Found.")

# ----------------------------------
# TOP BUY CARDS
# ----------------------------------

st.subheader("🔥 Top BUY Opportunities")

top_buy = (
    view
    .query("Signal=='BUY'")
    .sort_values("Score", ascending=False)
    .head(5)
)

if not top_buy.empty:

    cols = st.columns(5)

    for col, (_, row) in zip(cols, top_buy.iterrows()):

        with col:

            st.markdown(f"### 🟢 {row['Stock']}")

            st.metric(
                "BUY Price",
                f"₹ {row['Price']:.2f}"
            )

            st.write(f"⭐ Score : {row['Score']}")
            st.write(f"📈 RSI : {row['RSI']:.2f}")
            st.write(f"🎯 Target 1 : ₹ {row['Target1']:.2f}")
            st.write(f"🎯 Target 2 : ₹ {row['Target2']:.2f}")
            st.write(f"🛑 StopLoss : ₹ {row['StopLoss']:.2f}")

else:

    st.warning("No BUY Stocks Found.")

st.divider()


# ----------------------------------
# TOP SELL OPPORTUNITIES
# ----------------------------------

st.divider()

st.subheader("🔴 Top SELL Opportunities")

top_sell = view[view["Signal"] == "SELL"].head(5)

if not top_sell.empty:

    cols = st.columns(len(top_sell))

    for i, (_, row) in enumerate(top_sell.iterrows()):

        with cols[i]:

            st.error(row["Stock"])

            st.metric(
                "Sell Price",
                f"₹ {row['Price']:.2f}"
            )

            st.write(f"⭐ Score : {row['Score']}")
            st.write(f"🎯 Target 1 : ₹ {row['Target1']:.2f}")
            st.write(f"🎯 Target 2 : ₹ {row['Target2']:.2f}")
            st.write(f"🛑 StopLoss : ₹ {row['StopLoss']:.2f}")

else:

    st.info("No SELL Stocks Found.")


# ----------------------------------
# TABLE STYLE
# ----------------------------------

def highlight_signal(val):

    if val == "BUY":
        return "background-color:#00AA55;color:white;font-weight:bold"

    elif val == "WATCH":
        return "background-color:#FFC107;color:black;font-weight:bold"

    elif val == "SELL":
        return "background-color:#DC3545;color:white;font-weight:bold"

    return ""

# ----------------------------------
# BUY SIGNALS
# ----------------------------------

st.subheader("🟢 BUY SIGNALS")

buy_df = view[view["Signal"] == "BUY"]

if not buy_df.empty:

    st.dataframe(

        buy_df[
            [
                "Stock",
                "Price",
                "Entry",
                "StopLoss",
                "Target1",
                "Target2",
                "Score",
                "RSI"
            ]
        ],

        width="stretch",
        hide_index=True

    )

else:

    st.info("No BUY Signal")


# ----------------------------------
# SELL SIGNALS
# ----------------------------------

st.subheader("🔴 SELL SIGNALS")

sell_df = view[view["Signal"] == "SELL"]

if not sell_df.empty:

    st.dataframe(

        sell_df[
            [
                "Stock",
                "Price",
                "Entry",
                "StopLoss",
                "Target1",
                "Target2",
                "Score",
                "RSI"
            ]
        ],

        width="stretch",
        hide_index=True

    )

else:

    st.info("No SELL Signal")

st.subheader("📋 Complete Stock Scanner")

view["Risk"] = (

    (

        view["Target1"]

        -

        view["Entry"]

    )

    /

    (

        view["Entry"]

        -

        view["StopLoss"]

    )

).round(2)

styled = (

    view.style

    .background_gradient(
        subset=["Score"],
        cmap="RdYlGn"
    )

    .map(
        highlight_signal,
        subset=["Signal"]
    )

    .format({

        "Price":"{:.2f}",

        "Risk":"{:.2f}",

        "RSI":"{:.2f}",

        "Entry":"{:.2f}",

        "StopLoss":"{:.2f}",

        "Target1":"{:.2f}",

        "Target2":"{:.2f}"

    })

)

st.dataframe(

    styled,

    width="stretch",

    hide_index=True

)

# ----------------------------------
# DOWNLOAD CSV
# ----------------------------------

csv = view.to_csv(index=False).encode("utf-8")

st.download_button(

    "📥 Download CSV",

    csv,

    file_name="SwingKing_Result.csv",

    mime="text/csv"

)

st.divider()

# ----------------------------------
# CANDLESTICK CHART
# ----------------------------------

st.subheader("📈 Candlestick Chart")

if len(view) > 0:

    selected_stock = st.selectbox(
        "📈 Select Stock",
        view["Stock"].unique(),
        index=0
    )

    try:

        fig = plot_candlestick(selected_stock)

        st.plotly_chart(
            fig,
            width="stretch"
        )

    except Exception as e:

        st.error(f"Chart Error : {e}")

else:

    st.info("No stocks available to display.")

st.divider()

# ----------------------------------
# EXPORT EXCEL
# ----------------------------------

if not os.path.exists("exports"):

    os.makedirs("exports")

excel_file = "exports/SwingKing_Result.xlsx"

try:

    view.to_excel(
        excel_file,
        index=False
    )

    st.success("📁 Excel Exported Successfully")

except Exception as e:

    st.error(f"Excel Export Error : {e}")

# ----------------------------------
# LAST SCAN INFO
# ----------------------------------

st.caption(
    f"🕒 Last Scan : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)

st.caption(

    f"Scanner Version : 2.1 | Stocks Loaded : {len(view)}"

)

# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")

st.markdown(
    """
### 🚀 SwingKing Dashboard Pro v2.1

✅ Scanner Engine  
✅ Multi Stock Scan  
✅ Score Based Signals  
✅ BUY / WATCH / SELL Classification  
✅ CSV Download  
✅ Excel Export  
✅ Candlestick Chart  
✅ Auto Refresh  
✅ Market Status  
"""
)