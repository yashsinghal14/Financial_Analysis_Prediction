# get_data.py

# Import the necessary libraries
import yfinance as yf
import pandas as pd

# Define the stock ticker and the date range
# You can change 'AAPL' to any stock ticker you want
ticker_symbol = 'AAPL' 
start_date = '2019-01-01'
end_date = '2024-01-01'

# Fetch the data from Yahoo Finance
try:
    stock_data = yf.download(ticker_symbol, start=start_date, end=end_date)
    
    # Check if any data was downloaded
    if not stock_data.empty:
        # Save the data to a CSV file for later use
        output_file = f"{ticker_symbol}_historical_data.csv"
        stock_data.to_csv(output_file)
        print(f"Successfully downloaded data for {ticker_symbol} and saved to {output_file}")
    else:
        print(f"No data found for the ticker symbol: {ticker_symbol}")

except Exception as e:
    print(f"An error occurred: {e}")