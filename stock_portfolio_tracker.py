# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
portfolio = {}

# Taking input from user
n = int(input("Enter number of stocks you want to add: "))

for i in range(n):
    stock_name = input("\nEnter stock symbol (AAPL, TSLA, etc.): ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        portfolio[stock_name] = quantity
        print(f"{stock_name} Investment Value: ${investment}")
    else:
        print("Stock not found in database!")

print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares")

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-------------------------\n")

    for stock, qty in portfolio.items():
        value = stock_prices[stock] * qty
        file.write(f"{stock}: {qty} shares = ${value}\n")

    file.write(f"\nTotal Investment Value: ${total_investment}")

print("\nPortfolio data saved successfully in 'portfolio.txt'")