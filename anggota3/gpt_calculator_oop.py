class Calculator:
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        return x / y if y else None

calc = Calculator()

print(calc.add(5, 2))
print(calc.subtract(10, 3))
print(calc.multiply(4, 6))
print(calc.divide(20, 5))