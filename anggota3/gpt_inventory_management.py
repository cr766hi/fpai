class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, name, quantity):
        self.products[name] = self.products.get(name, 0) + quantity

    def update_stock(self, name, quantity):
        if name not in self.products:
            print("Product not found.")
            return

        self.products[name] = quantity

    def display_inventory(self):
        if not self.products:
            print("Inventory is empty.")
            return

        print("\nInventory")
        print("-" * 30)

        for name, quantity in self.products.items():
            print(f"{name}: {quantity}")


def main():
    inventory = Inventory()

    while True:
        print("\n1. Add Product")
        print("2. Update Stock")
        print("3. Display Inventory")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            name = input("Product name: ")
            quantity = int(input("Quantity: "))
            inventory.add_product(name, quantity)

        elif choice == "2":
            name = input("Product name: ")
            quantity = int(input("New quantity: "))
            inventory.update_stock(name, quantity)

        elif choice == "3":
            inventory.display_inventory()

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()