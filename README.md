# Stock Portfolio Tracker

## Project Description

A beginner-friendly, console-based Python application that lets a user build
a stock portfolio by entering stock symbols and quantities. The program uses
a predefined dictionary of stock prices to calculate the total investment and
can optionally save the portfolio to a TXT or CSV file.

## Features

- Displays all available stocks with their prices before data entry.
- Accepts any number of different stocks.
- Validates every stock symbol against a built-in price dictionary.
- Validates user input (empty, non-integer, negative or zero quantities).
- Calculates the investment for each holding: `Investment = Quantity x Price`.
- Prints a neat, formatted portfolio summary.
- Offers to save the portfolio as a TXT or CSV file.
- Uses only the Python standard library, no third-party packages required.

## Technologies Used

- Python 3 (standard library only)
- Dictionaries and lists for data storage
- Functions, loops and exception handling
- The `csv` module for writing CSV files

## Project Structure

```
StockPortfolioTracker/
│
├── main.py            # Entry point; ties the whole program together
├── stock_data.py      # Stock price dictionary + display function
├── portfolio.py       # Input collection, calculations and summary display
├── file_handler.py    # Saving the portfolio to TXT and CSV files
├── README.md          # This documentation file
├── portfolio.txt      # Generated when the user saves to TXT
└── portfolio.csv      # Generated when the user saves to CSV
```

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Open a terminal inside the project folder.
3. Run the program:

   ```bash
   python main.py
   ```

## Example Input

```
How many different stocks do you own? 2
Enter stock symbol: AAPL
Enter quantity for AAPL: 5
Enter stock symbol: TSLA
Enter quantity for TSLA: 3
Do you want to save the portfolio?
1. TXT File
2. CSV File
3. Exit
Enter your choice: 1
```

## Example Output

```
Welcome to the Stock Portfolio Tracker!

Available Stocks:
-----------------
AAPL     $180
TSLA     $250
GOOGL    $140
MSFT     $420
AMZN     $175
NFLX     $650
NVDA     $120
META     $510
-----------------

How many different stocks do you own? 2
Enter stock symbol: AAPL
Enter quantity for AAPL: 5
Enter stock symbol: TSLA
Enter quantity for TSLA: 3

========= STOCK PORTFOLIO =========

Stock      Price    Qty     Total

AAPL       180      5       900

TSLA       250      3       750

----------------------------------
Total Investment = $1650
----------------------------------

Do you want to save the portfolio?
1. TXT File
2. CSV File
3. Exit
Enter your choice: 1
Portfolio saved to portfolio.txt
```

### portfolio.txt

```
STOCK PORTFOLIO
----------------------------------
Stock : AAPL
Price : 180
Quantity : 5
Investment : 900
----------------------------------
Stock : TSLA
Price : 250
Quantity : 3
Investment : 750
----------------------------------
Total Investment : 1650
```

### portfolio.csv

```
Stock,Price,Quantity,Investment
AAPL,180,5,900
TSLA,250,3,750
Total,,,1650
```

## Future Enhancements

- Fetch live stock prices from the internet instead of using fixed values.
- Add a portfolio history and track buy/sell transactions over time.
- Support multiple currencies and portfolio diversification charts.
- Add a graphical user interface (GUI).
- Persist user data between sessions using a database.
