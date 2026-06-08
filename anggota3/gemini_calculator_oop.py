class Calculator:
    """A simple object-oriented calculator."""
    
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b

def main():
    calc = Calculator()
    
    print("Simple Calculator (OOP)")
    print("Options: add, subtract, multiply, divide")
    
    try:
        operation = input("Enter operation: ").strip().lower()
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if operation == "add":
            print(f"Result: {calc.add(num1, num2)}")
        elif operation == "subtract":
            print(f"Result: {calc.subtract(num1, num2)}")
        elif operation == "multiply":
            print(f"Result: {calc.multiply(num1, num2)}")
        elif operation == "divide":
            print(f"Result: {calc.divide(num1, num2)}")
        else:
            print("Invalid operation selected.")
            
    except ValueError:
        print("Invalid input: Please enter numeric values.")

if __name__ == "__main__":
    main()