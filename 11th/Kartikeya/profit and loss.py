cost_price = float(input("Enter the Cost Price: "))
selling_price = float(input("Enter the Selling Price: "))

if selling_price > cost_price:
    profit = selling_price - cost_price
    print("You made a profit of $", profit)
    print(f"Profit % = {(profit / cost_price) * 100}")
elif selling_price < cost_price:
    loss = cost_price - selling_price
    print("You incurred a loss of $", loss)
    print(f"Loss % = {(loss / cost_price) * 100}")
else:
    print("No profit, no loss.")
