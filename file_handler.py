"""
Module for saving the portfolio to files.

This module provides functions to write the portfolio data to either
a formatted TXT file or a CSV file.
"""

import csv


def save_to_txt(portfolio, total_investment, filename="portfolio.txt"):
    """
    Save the portfolio details to a formatted TXT file.

    Args:
        portfolio (list): A list of holding dictionaries.
        total_investment (int): The total investment across all holdings.
        filename (str): The name of the file to save to.
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("STOCK PORTFOLIO\n")
            file.write("-" * 34 + "\n")
            for holding in portfolio:
                file.write(f"Stock : {holding['symbol']}\n")
                file.write(f"Price : {holding['price']}\n")
                file.write(f"Quantity : {holding['quantity']}\n")
                file.write(f"Investment : {holding['investment']}\n")
                file.write("-" * 34 + "\n")
            file.write(f"Total Investment : {total_investment}\n")

        print(f"Portfolio saved to {filename}")
    except OSError as error:
        print(f"Error saving TXT file: {error}")


def save_to_csv(portfolio, total_investment, filename="portfolio.csv"):
    """
    Save the portfolio details to a CSV file.

    Args:
        portfolio (list): A list of holding dictionaries.
        total_investment (int): The total investment across all holdings.
        filename (str): The name of the file to save to.
    """
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Price", "Quantity", "Investment"])
            for holding in portfolio:
                writer.writerow(
                    [
                        holding["symbol"],
                        holding["price"],
                        holding["quantity"],
                        holding["investment"],
                    ]
                )
            writer.writerow(["Total", "", "", total_investment])

        print(f"Portfolio saved to {filename}")
    except OSError as error:
        print(f"Error saving CSV file: {error}")
