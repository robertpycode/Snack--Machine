print("Welcome to Snack Machine v2.0")

menu = {
    'Chips' : {'price': 2.0, 'stock': 5},
    'Chocolate' : {'price': 3.0, 'stock': 3},
    'Soda' : {'price': 1.0, 'stock': 1}
}


while True:
    print("\nOUR MENU\n")
    for item, details in menu.items():
        print(f"{item} -> ${details['price']:.2f} (Stock: {details['stock']})")

    if all (details['stock'] == 0 for details in menu.values()):
        print("\nSorry, all snacks are sold out. Please come back later!")
        break

    try:
        snack_name = input("\nEnter snack name (or enter 'exit' to quit): ").title()
        if snack_name.lower() == "exit":
            print("Goodbye!")
            break

        if snack_name in menu.keys():

            if menu[snack_name]['stock'] == 0:
                print(f"Sorry, {snack_name} is out of stock")
                continue

            quantity = menu[snack_name]['stock']
            user_quantity = int(input("Enter Quantity: "))

            if user_quantity <= 0:
                print("Please input valid quantity!")
                continue

            if user_quantity > quantity:
                print(f"Sorry, we have {quantity} {snack_name} available in stock now.")
                continue

            elif user_quantity <= quantity:
                print(f"We can provide your request of {user_quantity} {snack_name}.")

            snack_price = float(input("Enter Money: $"))
            change = snack_price - (menu[snack_name]['price'] * user_quantity)

            if change == 0:
                print(f"You have no change left. Enjoy your {snack_name}")
                menu[snack_name]['stock'] -= user_quantity

            elif change > 0:
                print(f"Your change is ${change:.2f}. Enjoy your {snack_name}")
                menu[snack_name]['stock'] -= user_quantity

            elif change < 0:
                print(f"Not enough money. You need ${abs(change):.2f} more.")

        else:
            print("Sorry, we don't have that snack.")

    except ValueError:
        print("Invalid input")