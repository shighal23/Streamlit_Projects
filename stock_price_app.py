import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

st.set_page_config(page_title="Stock Price Prediction", page_icon="📈")
st.title("📈 Stock Price Prediction App")

stock = st.selectbox(
    "Select Stock",
    ["AAPL", "GOOG", "MSFT", "TSLA", "AMZN"]
)

data = yf.download(stock, start="2026-01-01", progress=False)

if data.empty:
    st.error("No data found")
else:
    st.subheader("📊 Historical Stock Data")
    st.dataframe(data.tail())

    st.subheader("📉 Closing Price Chart")
    fig, ax = plt.subplots()
    ax.plot(data.index, data["Close"])
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.set_title(f"{stock} Closing Price")
    st.pyplot(fig)
    
    data = data.reset_index()
    data["Day"] = np.arange(len(data))

    x = data[["Day"]]
    y = data["Close"]

    model = LinearRegression()
    model.fit(x, y)

    next_day = [[len(data)]]
    predicted_price = model.predict(next_day).item()

    st.subheader("🔮 Predicted Next Day Price")
    st.success(f"₹ {predicted_price:.2f}")

