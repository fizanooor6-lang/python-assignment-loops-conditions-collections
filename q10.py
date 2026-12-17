#Shopping Cart Menu

cart = {}

while True:

    print("\n1. Add item")
    print("2. View cart")
    print("3. Checkout")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter item name: ")
        price = float(input("Enter item price: "))

        cart[name] = price

        print("Item added successfully")

    elif choice == "2":

        total = 0

        for name, price in cart.items():
            print(name, price)
            total = total + price

        print("Total:", total)

    elif choice == "3":

        total = 0

        for price in cart.values():
            total = total + price

        if total > 5000:
            discount = total * 0.10
            total = total - discount
            print("Discount:", discount)

        print("Final Total:", total)
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice")
