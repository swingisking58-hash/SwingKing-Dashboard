import pandas as pd

df = pd.read_csv("security_id_list.csv", low_memory=False)

result = df[
    (df["SEM_EXM_EXCH_ID"] == "NSE") &
    (df["SEM_SEGMENT"] == "E") &
    (df["SM_SYMBOL_NAME"] == "BHARAT ELECTRONICS LTD")
]

print(result[[
    "SEM_SMST_SECURITY_ID",
    "SEM_TRADING_SYMBOL",
    "SM_SYMBOL_NAME"
]])
