"""
Module for the stock price data.

This module stores the predefined prices of all available stocks
and provides a helper function to display them to the user.
"""

# Dictionary holding the price of each stock.
# The symbol is the key and the price per share is the value.
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 175,
    "NFLX": 650,
    "NVDA": 120,
    "META": 510,
}


def display_available_stocks():
    """
    Display the list of available stocks together with their prices.

    The output is printed in a neat, aligned table format so the user
    can easily read every stock symbol and its current price.
    """
    print("\nAvailable Stocks:")
    print("-" * 17)
    for symbol, price in stock_prices.items():
        print(f"{symbol:<8} ${price}")
    print("-" * 17)
