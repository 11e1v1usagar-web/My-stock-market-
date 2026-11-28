import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(page_title="My Stock App")
st.title("My Stock Chart App")

symbol = st.text_input("NSE symbol", "RELIANCE").upper()
period = st.selectbox("Period", ["5d", "1mo", "6mo", "1y", "5y"], index=2)
interval = st.selectbox("Interval", ["5m", "15m", "1h", "1d", "1wk"], index=3)

@st.cache_data(ttl=300)
def load(sym, period, interval):
    df = yf.download(sym + ".NS", period=period, interval=interval)
    df.columns = df.columns.get_level_values(0)
    return df

df = load(symbol, period, interval)

if df.empty:
    st.error("No data. Symbol or period/interval check madi.")
else:
    df["EMA9"] = df["Close"].ewm(span=9).mean()
    df["EMA21"] = df["Close"].ewm(span=21).mean()
    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=df.index, open=df["Open"], high=df["High"],
        low=df["Low"], close=df["Close"], name="Price"))
    fig.add_trace(go.Scatter(x=df.index, y=df["EMA9"], name="EMA 9"))
    fig.add_trace(go.Scatter(x=df.index, y=df["EMA21"], name="EMA 21"))
    fig.update_layout(xaxis_rangeslider_visible=False, height=450)
    st.plotly_chart(fig, use_container_width=True)
