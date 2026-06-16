# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

# Number of different stocks
n = int(input("Enter the number of stocks you want to add: "))

# Input stock names and quantities
for i in range(n):
    stock_name = input("\nEnter stock symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not found! Skipping...")

# Calculate total investment
print("\n----- Portfolio Summary -----")
for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")

print("\nTotal Investment Value = $", total_investment)

# Save result to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("----- Portfolio Summary -----\n")
    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio summary has been saved to 'portfolio_summary.txt'")
