#Stock Portfolio Tracker — Task 2
import csv
import os

#Stock prices (in INR)
STOCK_PRICES = {
    "RELIANCE":  2950.75,
    "TCS":       3850.40,
    "INFY":      1475.60,
    "HDFCBANK":  1620.30,
    "WIPRO":      480.90,
    "TATAMOTORS": 995.50,
    "SBIN":       820.15,
    "ADANIENT":  2730.80,
}

def show_available_stocks():
    print("\nAvailable Stocks:")
    print(f"  {'Symbol':<12} {'Price (INR)':>12}")
    print(f"  {'-'*12} {'-'*12}")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<12} ₹{price:>11.2f}")
    print()

def get_portfolio_name():
    name = input("  Enter a name for your portfolio: ").strip()
    if not name:
        name = "My Portfolio"
    return name

def get_portfolio_from_user():
    portfolio = {}
    print("\nEnter your stock holdings (type 'done' when finished).")
    print("Example: TCS 10  →  10 shares of TCS\n")

    while True:
        entry = input("Stock symbol & quantity (or 'done'): ").strip().upper()

        if entry == "DONE":
            break

        parts = entry.split()

        if len(parts) != 2:
            print("Please enter in the format: SYMBOL QUANTITY  (e.g. TCS 10)")
            continue

        symbol, qty_str = parts

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' not found. Choose from: {', '.join(STOCK_PRICES.keys())}")
            continue

        try:
            qty = int(qty_str)
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Quantity must be a positive whole number.")
            continue

        if symbol in portfolio:
            portfolio[symbol] += qty
            print(f"Updated {symbol} to {portfolio[symbol]} shares.")
        else:
            portfolio[symbol] = qty
            print(f"Added {symbol} × {qty}.")

    return portfolio

def display_summary(portfolio, portfolio_name):
    if not portfolio:
        print("\n  No stocks in portfolio.")
        return 0

    # Build rows and sort by value (highest first)
    rows = []
    for symbol, qty in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * qty
        rows.append((symbol, qty, price, value))

    rows.sort(key=lambda x: x[3], reverse=True)

    print("\n" + "=" * 58)
    print(f"{portfolio_name.upper()}")
    print("=" * 58)
    print(f"  {'Symbol':<12} {'Qty':>6} {'Price (INR)':>12} {'Value (INR)':>12}")
    print(f"  {'-'*12} {'-'*6} {'-'*12} {'-'*12}")

    total = 0
    for symbol, qty, price, value in rows:
        total += value
        print(f"  {symbol:<12} {qty:>6} ₹{price:>11.2f} ₹{value:>11.2f}")

    print(f"{'-'*12} {'-'*6} {'-'*12} {'-'*12}")
    print(f"{'TOTAL':<12} {'':>6} {'':>12} ₹{total:>11.2f}")
    print("=" * 58)

    # Best and worst performer by price
    best  = max(rows, key=lambda x: x[2])
    worst = min(rows, key=lambda x: x[2])
    print(f"\nHighest Priced : {best[0]}  (₹{best[2]:,.2f}/share)")
    print(f"Lowest Priced  : {worst[0]}  (₹{worst[2]:,.2f}/share)")

    return total, rows

def save_results(portfolio_name, total, rows):
    print("\nWould you like to save your portfolio?")
    print("1. Save as .txt")
    print("2. Save as .csv")
    print("3. Don't save")

    choice = input("\nEnter choice (1/2/3): ").strip()

    if choice == "1":
        filename = "portfolio_summary.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"{portfolio_name.upper()}\n")
            f.write("=" * 50 + "\n")
            f.write(f"{'Symbol':<12} {'Qty':>6} {'Price (INR)':>12} {'Value (INR)':>12}\n")
            f.write("-" * 50 + "\n")
            for symbol, qty, price, value in rows:
                f.write(f"{symbol:<12} {qty:>6} ₹{price:>11.2f} ₹{value:>11.2f}\n")
            f.write("-" * 50 + "\n")
            f.write(f"{'TOTAL':<30} ₹{total:>11.2f}\n")
        print(f"Saved to '{filename}'")

    elif choice == "2":
        filename = "portfolio_summary.csv"
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([portfolio_name])
            writer.writerow(["Symbol", "Quantity", "Price (INR)", "Value (INR)"])
            for symbol, qty, price, value in rows:
                writer.writerow([symbol, qty, f"{price:.2f}", f"{value:.2f}"])
            writer.writerow([])
            writer.writerow(["TOTAL", "", "", f"{total:.2f}"])
        print(f"Saved to '{filename}'")

    else:
        print("Results not saved.")

def main():
    print("=" * 58)
    print("STOCK PORTFOLIO TRACKER")
    print("=" * 58)

    portfolio_name = get_portfolio_name()

    show_available_stocks()

    portfolio = get_portfolio_from_user()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    result = display_summary(portfolio, portfolio_name)
    if result == 0:
        return

    total, rows = result
    save_results(portfolio_name, total, rows)

    print("\nThanks for using Stock Portfolio Tracker!\n")

if __name__ == "__main__":
    main()