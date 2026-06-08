class InventoryManager:
    """Manages product inventory, including stock levels and prices."""
    def __init__(self):
        self.inventory = {}

    def add_product(self, product_id, name, price, quantity):
        """Adds a new product or updates stock if product_id exists."""
        if product_id in self.inventory:
            self.inventory[product_id]['quantity'] += quantity
            print(f"Updated stock for '{name}'. New quantity: {self.inventory[product_id]['quantity']}")
        else:
            self.inventory[product_id] = {
                'name': name,
                'price': float(price),
                'quantity': int(quantity)
            }
            print(f"Product '{name}' added to inventory.")

    def remove_product(self, product_id):
        """Removes a product from the inventory."""
        if product_id in self.inventory:
            removed = self.inventory.pop(product_id)
            print(f"Product '{removed['name']}' removed from inventory.")
        else:
            print("Error: Product ID not found.")

    def display_inventory(self):
        """Displays all items currently in inventory."""
        print("\n--- Current Inventory ---")
        if not self.inventory:
            print("Inventory is empty.")
        else:
            for pid, details in self.inventory.items():
                print(f"ID: {pid} | Name: {details['name']} | Price: ${details['price']:.2f} | Quantity: {details['quantity']}")
        print("-------------------------\n")


if __name__ == "__main__":
    manager = InventoryManager()

    # Demonstration
    manager.add_product("P001", "Laptop", 999.99, 10)
    manager.add_product("P002", "Mouse", 25.50, 50)
    manager.add_product("P001", "Laptop", 999.99, 5) # Update existing
    
    manager.display_inventory()
    
    manager.remove_product("P002")
    
    manager.display_inventory()