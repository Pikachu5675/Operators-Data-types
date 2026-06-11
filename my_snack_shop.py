snack_name="chips"
price=1.5
quantity=10
available=True
print("Welcome to my Snack Shop!")
print("We have", quantity, snack_name, "available for £", price, "each.")
print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(available))
total_cost = price * quantity
print("The total cost of all the", snack_name, "is £", total_cost)
print("Is the price less than £2?", price < 2)
print("Is the quantity greater than 5?", quantity > 5)
shop_name="My Snack Shop"
print("The lenght of the store name is", len(shop_name))
price_initial=1.5
price_new=2
temp=price_initial
price_initial=price_new
price_new=temp
print("The new price is £", price_initial)
print("The old price was £", price_new)