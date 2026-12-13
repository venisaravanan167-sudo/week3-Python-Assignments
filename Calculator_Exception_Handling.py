class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error: Cannot divide by zero"


c = Calculator()

a = 20
b = 10

print("Addition:", c.add(a, b))
print("Subtraction:", c.subtract(a, b))
print("Multiplication:", c.multiply(a, b))
print("Division:", c.divide(a, b))

print("Division:", c.divide(20, 0))