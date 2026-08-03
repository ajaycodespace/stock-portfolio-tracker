"""
Module for handling the user's portfolio.

This module is responsible for:
    - Collecting stock symbols and quantities from the user.
    - Calculating the investment amount for every holding.
    - Displaying a formatted summary of the whole portfolio.
"""

from stock_data import stock_prices, display_available_stocks


def get_user_portfolio():
    """
    Collect the stock symbols and quantities owned by the user.

    First asks how many different stocks the user owns, then loops
    through that many iterations to gather each stock symbol and quantity.

    Returns:
        list: A list of tuples in the form (symbol, quantity).
    """
    display_available_stocks()

    number_of_stocks = _get_stock_count()
    portfolio = []

    for _ in range(number_of_stocks):
        symbol = _get_valid_symbol()
        quantity = _get_valid_quantity(symbol)
        portfolio.append((symbol, quantity))

    return portfolio


def _get_stock_count():
    """
    Ask the user how many different stocks they own.

    Keeps asking until a valid positive whole number is entered.
    Handles empty input, non-integer input and non-positive numbers.

    Returns:
        int: The number of different stocks the user owns.
    """
    while True:
        user_input = input("How many different stocks do you own? ").strip()

        # Handle empty input.
        if not user_input:
            print("Empty input. Please enter a number.")
            continue

        # Handle input that is not an integer.
        try:
            count = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        # Handle zero or negative counts.
        if count <= 0:
            print("Please enter a positive number.")
            continue

        return count


def _get_valid_symbol():
    """
    Ask the user to enter a stock symbol until a valid one is given.

    Handles empty input and symbols that are not in the stock dictionary.

    Returns:
        str: A valid uppercase stock symbol.
    """
    while True:
        symbol = input("Enter stock symbol: ").strip().upper()

        # Handle empty input.
        if not symbol:
            print("Empty input. Please enter a stock symbol.")
            continue

        # Handle symbols that do not exist in the stock dictionary.
        if symbol in stock_prices:
            return symbol

        print(f"Error: '{symbol}' is not in the available stocks. Try again.")


def _get_valid_quantity(symbol):
    """
    Ask the user to enter a quantity until a valid positive integer is given.

    Handles empty input, non-integer input, negative quantities and zero.

    Args:
        symbol (str): The stock symbol the quantity belongs to.

    Returns:
        int: A valid positive quantity.
    """
    while True:
        user_input = input(f"Enter quantity for {symbol}: ").strip()

        # Handle empty input.
        if not user_input:
            print("Empty input. Please enter a quantity.")
            continue

        # Handle input that is not an integer.
        try:
            quantity = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        # Handle negative quantities.
        if quantity < 0:
            print("Quantity cannot be negative.")
            continue

        # Handle zero quantity.
        if quantity == 0:
            print("Quantity must be greater than zero.")
            continue

        return quantity


def calculate_portfolio(raw_portfolio):
    """
    Calculate the investment for every stock in the raw portfolio.

    Investment = Quantity x Stock Price

    Args:
        raw_portfolio (list): A list of (symbol, quantity) tuples.

    Returns:
        list: A list of dictionaries, each containing the symbol,
              price, quantity and the computed investment.
    """
    calculated_portfolio = []

    for symbol, quantity in raw_portfolio:
        price = stock_prices[symbol]
        investment = quantity * price

        calculated_portfolio.append(
            {
                "symbol": symbol,
                "price": price,
                "quantity": quantity,
                "investment": investment,
            }
        )

    return calculated_portfolio


def display_summary(portfolio):
    """
    Display a formatted summary of the portfolio.

    Args:
        portfolio (list): A list of holding dictionaries produced by
                          calculate_portfolio.

    Returns:
        int: The total investment across all holdings.
    """
    total_investment = sum(holding["investment"] for holding in portfolio)

    print("\n========= STOCK PORTFOLIO =========")
    print()
    print("Stock      Price    Qty     Total")
    print()
    for holding in portfolio:
        print(
            f"{holding['symbol']:<10} {holding['price']:<8} "
            f"{holding['quantity']:<8} {holding['investment']:<8}"
        )
        print()
    print("----------------------------------")
    print(f"Total Investment = ${total_investment}")
    print("----------------------------------")

    return total_investment
