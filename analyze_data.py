# analyze_data.py

# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Define the input file and a plot title
input_file = 'AAPL_historical_data.csv'
plot_title = 'AAPL Price and Returns'

# --- Load the data ---
try:
    stock_data = pd.read_csv(input_file, parse_dates=True)
    if stock_data.empty:
        print(f"Error: The file {input_file} is empty.")
    else:
        print("Data loaded successfully.")
except FileNotFoundError:
    print(f"Error: The file {input_file} was not found. Please run get_data.py first.")
    exit()

# --- FINANCIAL MODELING AND ANALYSIS ---

# Convert the 'Close' column to a numeric type, coercing errors
# This is the crucial fix for the TypeError.
stock_data['Close'] = pd.to_numeric(stock_data['Close'], errors='coerce')

# Drop any rows with NaN values that might have been introduced during the conversion
stock_data.dropna(subset=['Close'], inplace=True)

# 1. Calculate Daily Returns
# The .pct_change() method calculates the percentage change between the current and a prior element.
stock_data['Daily Returns'] = stock_data['Close'].pct_change().dropna()

# 2. Calculate Annualized Volatility
# Volatility is the standard deviation of returns. We annualize it by multiplying by the square root of the number of trading days in a year (252).
annualized_volatility = stock_data['Daily Returns'].std() * np.sqrt(252)
print(f"\nAnnualized Volatility: {annualized_volatility:.2%}")

# 3. Calculate 95% Value at Risk (VaR)
# VaR at 95% confidence is the 5th percentile of the daily returns.
# This means there is a 5% chance the stock will lose more than this amount on a given day.
var_95 = stock_data['Daily Returns'].quantile(0.05)
print(f"95% Value at Risk (VaR): {var_95:.2%}")

# --- Visualization ---

# Create a figure with two subplots for price and returns
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)
fig.suptitle(f'Financial Analysis of {plot_title}', fontsize=16)

# Plot the stock's closing price
ax1.plot(stock_data['Close'], color='blue')
ax1.set_title('Stock Closing Price')
ax1.set_ylabel('Price ($)')
ax1.grid(True)

# Plot the daily returns
ax2.hist(stock_data['Daily Returns'].dropna(), bins=50, color='gray', edgecolor='black')
ax2.set_title('Daily Returns Distribution')
ax2.set_xlabel('Daily Returns')
ax2.set_ylabel('Frequency')
ax2.grid(True)
ax2.axvline(var_95, color='red', linestyle='--', linewidth=2, label=f'95% VaR: {var_95:.2%}')
ax2.legend()

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()
