class ShoppingCart:
    """Manages a collection of items in a shopping cart."""
    def __init__(self):
        self.items = {}

    def add_item(self, name, price, quantity=1):
        if name in self.items:
            self.items[name]['quantity'] += quantity
        else:
            self.items[name] = {'price': float(price), 'quantity': int(quantity)}
        print(f"Added {quantity} x {name} to the cart.")

    def remove_item(self, name):
        if name in self.items:
            del self.items[name]
            print(f"Removed {name} from the cart.")
        else:
            print(f"Item '{name}' not found in cart.")

    def calculate_total(self):
        return sum(item['price'] * item['quantity'] for item in self.items.values())

    def display_cart(self):
        print("\n--- Shopping Cart ---")
        if not self.items:
            print("Cart is empty.")
        else:
            for name, details in self.items.items():
                print(f"{name}: {details['quantity']} x ${details['price']:.2f} = ${details['price'] * details['quantity']:.2f}")
            print(f"Total: ${self.calculate_total():.2f}")
        print("---------------------\n")


if __name__ == "__main__":
    cart = ShoppingCart()

    # Demonstration
    cart.add_item("Apple", 0.50, 4)
    cart.add_item("Bread", 2.50, 1)
    cart.add_item("Milk", 3.00, 2)
    
    cart.display_cart()
    
    cart.remove_item("Apple")
    
    cart.display_cart()