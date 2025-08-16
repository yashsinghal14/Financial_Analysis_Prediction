import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Page configuration
st.set_page_config(page_title="Financial Analysis Dashboard", layout="wide")

st.title("📊 Financial Analysis Dashboard")

# Sidebar user inputs
st.sidebar.header("Stock Data Inputs")
ticker_symbol = st.sidebar.text_input("Enter Stock Ticker Symbol (e.g., AAPL, MSFT)", "AAPL")
start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("today"))

# Fetch data
def get_stock_data(ticker, start, end):
    try:
        data = yf.download(ticker, start=start, end=end)
        if data.empty:
            return None, "No data found for the given ticker/date range."
        return data, None
    except Exception as e:
        return None, f"Error fetching data: {str(e)}"

stock_data, error_message = get_stock_data(ticker_symbol, start_date, end_date)

if error_message:
    st.error(error_message)

else:
    # Calculate daily returns
    stock_data['Daily Returns'] = stock_data['Close'].pct_change()

    # Remove NaNs for analysis
    valid_returns = stock_data['Daily Returns'].dropna()

    # Check if we have valid returns data
    if valid_returns.empty:
        st.warning("No valid returns data. This could be due to too short a date range or market holidays.")
    else:
        # ---- CALCULATIONS ----
        annualized_volatility = valid_returns.std() * np.sqrt(252)
        var_95 = valid_returns.quantile(0.05)

        # ---- METRICS ----
        col1, col2 = st.columns(2)
        col1.metric("Annualized Volatility", f"{annualized_volatility:.2%}")
        col2.metric("95% Value at Risk (VaR)", f"{var_95:.2%}")

        # ---- PLOT ----
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)
        fig.suptitle(f'Financial Analysis of {ticker_symbol.upper()}', fontsize=16)

        # Closing Price Chart
        ax1.plot(stock_data.index, stock_data['Close'], color='blue')
        ax1.set_title('Stock Closing Price')
        ax1.set_ylabel('Price ($)')
        ax1.grid(True)

        # Daily Returns Histogram
        ax2.hist(valid_returns, bins=50, color='gray', edgecolor='black')
        ax2.set_title('Daily Returns Distribution')
        ax2.axvline(var_95, color='red', linestyle='--', linewidth=2, label=f'95% VaR: {var_95:.2%}')
        ax2.legend()
        ax2.grid(True)

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        st.pyplot(fig)

    # ---- DEBUG INFO ----
    with st.expander("Debug Info"):
        st.write("Data shape:", stock_data.shape)
        st.write("First few rows:", stock_data.head())
        st.write("Daily Returns info:", stock_data['Daily Returns'].describe())
