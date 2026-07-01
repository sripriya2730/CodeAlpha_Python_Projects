# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0

print("Available Stocks:")
for stock in stock_prices:
    print(stock)

n = int(input("\nEnter the number of stocks you want to buy: "))

for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        print("Investment in", stock_name, "=", investment)
    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total_investment)

# Save result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value = " + str(total_investment))
file.close()

print("Result saved successfully in portfolio.txt")