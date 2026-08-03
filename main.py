"""
Main entry point for the Stock Portfolio Tracker application.

Run this file directly to start the program.
"""

from file_handler import save_to_txt, save_to_csv
from portfolio import get_user_portfolio, calculate_portfolio, display_summary


def save_portfolio(portfolio, total_investment):
    """
    Let the user choose whether to save the portfolio to a file.

    The menu keeps repeating until the user selects Exit (option 3),
    so the same portfolio can be saved to both TXT and CSV if wanted.

    Args:
        portfolio (list): A list of holding dictionaries.
        total_investment (int): The total investment across all holdings.
    """
    while True:
        print("\nDo you want to save the portfolio?")
        print("1. TXT File")
        print("2. CSV File")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            save_to_txt(portfolio, total_investment)
        elif choice == "2":
            save_to_csv(portfolio, total_investment)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


def main():
    """Run the main program flow of the application."""
    print("Welcome to the Stock Portfolio Tracker!\n")

    # Step 1: Collect the stocks and quantities from the user.
    raw_portfolio = get_user_portfolio()

    # Step 2: Calculate the investment for every holding.
    portfolio = calculate_portfolio(raw_portfolio)

    # Step 3: Show the formatted summary and get the total investment.
    total_investment = display_summary(portfolio)

    # Step 4: Ask the user if they want to save the portfolio.
    save_portfolio(portfolio, total_investment)

    print("\nGoodbye!")


if __name__ == "__main__":
    main()
