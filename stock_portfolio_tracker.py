
# CodeAlpha - Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("======================================")
print("       STOCK PORTFOLIO TRACKER")
print("======================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter the quantity of each stock.")

# Get stock quantities from user
for stock, price in stock_prices.items():

    while True:
        try:
            quantity = int(input(f"\nQuantity of {stock}: "))

            if quantity < 0:
                print("Please enter a positive quantity.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    if quantity > 0:
        portfolio[stock] = quantity
        total_investment += price * quantity

# Display portfolio summary
print("\n========== PORTFOLIO SUMMARY ==========")

if portfolio:
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity

        print(f"{stock}: {quantity} shares x ${price} = ${value}")
else:
    print("No stocks added to portfolio.")

print("---------------------------------------")
print(f"Total Investment: ${total_investment:.2f}")

# Save portfolio to text file
save = input("\nDo you want to save the result? (yes/no): ").lower()

if save == "yes":

    with open("portfolio_summary.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("=======================\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity

            file.write(f"{stock}: {quantity} shares = ${value}\n")

        file.write(f"\nTotal Investment: ${total_investment:.2f}")

    print("Portfolio saved successfully!")

print("\nThank you for using Stock Portfolio Tracker!")