import csv
import os
import sys
from datetime import datetime

def save_to_txt(portfolio, stock_prices, total_investment, ask_update=True):
    """Save portfolio to TXT in CSV-style format"""
    file_exists = os.path.exists("portfolio.txt")

    with open("portfolio.txt", "a") as file:
        # Write header only if file is new
        if not file_exists:
            file.write("Stock,   Quantity,   Price per Share,    Investment Value,  Timestamp\n")

        for stock, qty in portfolio.items():
            file.write(f"{stock},     {qty},     {stock_prices[stock]},     {stock_prices[stock] * qty},      {datetime.now()}\n")
        file.write(f"Total:    {total_investment},\n\n")
    print("✅ Portfolio added to portfolio.txt")

    # Ask if CSV should be updated too
    if ask_update and os.path.exists("portfolio.csv"):
        choice = input("Do you also want to update portfolio.csv? (yes/no): ").lower()
        if choice == "yes":
            save_to_csv(portfolio, stock_prices, total_investment, ask_update=False)


def save_to_csv(portfolio, stock_prices, total_investment, ask_update=True):
    """Save portfolio to CSV and optionally update TXT too"""
    file_exists = os.path.exists("portfolio.csv")

    with open("portfolio.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Stock", "Quantity", "Price per Share", "Investment Value", "Timestamp"])
        for stock, qty in portfolio.items():
            writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock] * qty, datetime.now()])
        writer.writerow(["Total", "", "", total_investment, ""])
        writer.writerow([])
    print("✅ Portfolio added to portfolio.csv")

    # Ask if TXT should be updated too
    if ask_update and os.path.exists("portfolio.txt"):
        choice = input("Do you also want to update portfolio.txt? (yes/no): ").lower()
        if choice == "yes":
            save_to_txt(portfolio, stock_prices, total_investment, ask_update=False)


def check_portfolio():
    """Read portfolio from TXT or CSV"""
    print("\n📂 Checking saved portfolio...\n")

    if os.path.exists("portfolio.txt"):
        print("📑 TXT Portfolio:")
        with open("portfolio.txt", "r") as file:
            print(file.read())
    elif os.path.exists("portfolio.csv"):
        print("📊 CSV Portfolio:")
        with open("portfolio.csv", "r") as file:
            print(file.read())
    else:
        print("❌ No saved portfolio found.")


def stock_portfolio_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 135,
        "MSFT": 320,
        "AMZN": 140
    }

    while True:
        portfolio = {}
        print("\n📈 Welcome to Stock Portfolio Tracker 📊")
        print("Available stocks and their prices:")
        for stock, price in stock_prices.items():
            print(f"{stock}: ${price}")

        # Input loop
        while True:
            stock_name = input("\nEnter stock symbol (or 'done' to finish): ").upper()

            if stock_name == "DONE":
                break
            if stock_name not in stock_prices:
                print("❌ Invalid stock symbol! Try again.")
                continue

            try:
                qty = int(input(f"Enter quantity of {stock_name}: "))
            except ValueError:
                print("⚠️ Please enter a valid number!")
                continue

            portfolio[stock_name] = portfolio.get(stock_name, 0) + qty

        # If user entered nothing
        if not portfolio:
            print("⚠️ No stocks added. Returning to start...")
            continue

        # Calculate portfolio
        total_investment = sum(stock_prices[stock] * qty for stock, qty in portfolio.items())

        print("\n📝 Your Portfolio:")
        for stock, qty in portfolio.items():
            print(f"{stock} ({qty} shares) → ${stock_prices[stock] * qty}")
        print(f"\n💰 Total Investment Value: ${total_investment}")

        # Ask user which format to save
        save_choice = input("\nDo you want to save as TXT or CSV? ").lower()
        if save_choice == "txt":
            save_to_txt(portfolio, stock_prices, total_investment)
        elif save_choice == "csv":
            save_to_csv(portfolio, stock_prices, total_investment)
        else:
            print("⚠️ Invalid choice, nothing saved.")

        # Ask if user wants to check saved data
        check_choice = input("\nDo you want to check saved portfolio? (yes/no): ").lower()
        if check_choice == "yes":
            check_portfolio()

        # Ask if user wants to close program
        exit_choice = input("\nDo you want to close the program? (yes/no): ").lower()
        if exit_choice == "yes":
            print("👋 Closing program. Goodbye!")
            sys.exit(0)
        else:
            print("🔄 Add more stocks again...")


# Run the program
stock_portfolio_tracker()
