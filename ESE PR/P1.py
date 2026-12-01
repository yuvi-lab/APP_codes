class Order:
    def __init__(self, customer_name, food_item, amount, category):
        self.customer_name = customer_name
        self.food_item = food_item
        self.amount = amount
        self.category = category

    def display_order(self):
        print("Customer Name:", self.customer_name)
        print("Food Item:", self.food_item)
        print("Order Amount: Rs.", self.amount)
        print("Category:", self.category)
        print("---------------------------")


class Restaurant:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)
        print("Order added successfully!")

    def display_all_orders(self):
        if len(self.orders) == 0:
            print("No orders available.")
        else:
            print("\n===== ALL FOOD ORDERS =====")
            for order in self.orders:
                order.display_order()


# Main Program
restaurant = Restaurant()

while True:
    print("\n===== HOTEL FOOD ORDERING SYSTEM =====")
    print("1. Add Order")
    print("2. Display All Orders")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Customer Name: ")
        food = input("Enter Food Item: ")
        amount = float(input("Enter Order Amount: Rs. "))

        category = input("Enter Category (Veg/Non-Veg): ").title()

        if category not in ["Veg", "Non-Veg"]:
            print("Invalid category!")
            continue

        order = Order(name, food, amount, category)
        restaurant.add_order(order)

    elif choice == "2":
        restaurant.display_all_orders()

    elif choice == "3":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")
