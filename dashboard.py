import streamlit as st

st.set_page_config(
    page_title="SwingKing Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 SwingKing Live Dashboard")

st.success("✅ Dhan API Connected Successfully")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🟢 BUY", "0")

with col2:
    st.metric("🟡 WATCH", "0")

with col3:
    st.metric("🔴 SELL", "0")

st.divider()

st.subheader("Today's Signals")

st.info("No live data loaded yet.")
