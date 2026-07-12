import pandas as pd


# -----------------------------------
# Sample Portfolio
# -----------------------------------

def load_portfolio():

    portfolio = [

        {
            "Stock": "RELIANCE.NS",
            "Qty": 10,
            "BuyPrice": 1450.00
        },

        {
            "Stock": "TCS.NS",
            "Qty": 5,
            "BuyPrice": 3250.00
        },

        {
            "Stock": "INFY.NS",
            "Qty": 15,
            "BuyPrice": 1525.00
        }

    ]

    return pd.DataFrame(portfolio)


# -----------------------------------
# Portfolio Summary
# -----------------------------------

def portfolio_summary(portfolio_df, scanner_df):

    rows = []

    total_investment = 0
    total_current = 0

    for _, p in portfolio_df.iterrows():

        stock = p["Stock"]

        current = scanner_df.loc[
            scanner_df["Stock"] == stock,
            "Price"
        ]

        if len(current) == 0:
            continue

        current = float(current.values[0])

        qty = float(p["Qty"])

        buy = float(p["BuyPrice"])

        investment = qty * buy

        current_value = qty * current

        pnl = current_value - investment

        pnl_percent = (pnl / investment) * 100

        rows.append({

            "Stock": stock,

            "Qty": qty,

            "Buy": round(buy,2),

            "Current": round(current,2),

            "Investment": round(investment,2),

            "CurrentValue": round(current_value,2),

            "PnL": round(pnl,2),

            "PnL%": round(pnl_percent,2)

        })

        total_investment += investment
        total_current += current_value

    summary = pd.DataFrame(rows)

    total_pnl = total_current - total_investment

    return (
        summary,
        round(total_investment,2),
        round(total_current,2),
        round(total_pnl,2)
    )