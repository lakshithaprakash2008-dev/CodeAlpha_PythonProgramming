stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}
portfolio = {}
total_investment = 0
print("===== STOCK PORTFOLIO TRACKER =====")
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)
n = int(input("\nEnter number of stocks to purchase: "))
for i in range(n):
    stock = input("\nEnter stock name: ").upper()
    if stock not in stock_prices:
        print("Stock not available!")
        continue
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Quantity must be positive!")
        continue
    investment = stock_prices[stock] * quantity
    portfolio[stock] = portfolio.get(stock, 0) + quantity
    total_investment += investment
    print("Investment in", stock, "=", investment)
print("\n===== PORTFOLIO SUMMARY =====")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print("Stock:", stock)
    print("Quantity:", quantity)
    print("Price:", stock_prices[stock])
    print("Total:", value)
print("\nTotal Investment =", total_investment)
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("-----------------------\n")
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock} - Quantity: {quantity}, "
            f"Price: {stock_prices[stock]}, Total: {value}\n"
        )
    file.write("\nTotal Investment: " + str(total_investment))
print("\nPortfolio saved successfully in portfolio.txt")