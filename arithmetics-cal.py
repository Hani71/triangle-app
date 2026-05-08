class Calculator:
    def __init__(self):
        self.history = []

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        return a ** b

    def modulus(self, a, b):
        return a % b

    def floor_div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a // b

    def save_history(self, expression, result):
        self.history.append(f"{expression} = {result}")

    def show_history(self):
        print("\n--- Calculation History ---")
        for item in self.history:
            print(item)


def main():
    calc = Calculator()

    while True:
        print("\n===== ADVANCED CALCULATOR =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Modulus")
        print("7. Floor Division")
        print("8. Show History")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == "9":
            print("Exiting calculator...")
            break

        if choice == "8":
            calc.show_history()
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = calc.add(a, b)
                expr = f"{a} + {b}"

            elif choice == "2":
                result = calc.subtract(a, b)
                expr = f"{a} - {b}"

            elif choice == "3":
                result = calc.multiply(a, b)
                expr = f"{a} * {b}"

            elif choice == "4":
                result = calc.divide(a, b)
                expr = f"{a} / {b}"

            elif choice == "5":
                result = calc.power(a, b)
                expr = f"{a} ^ {b}"

            elif choice == "6":
                result = calc.modulus(a, b)
                expr = f"{a} % {b}"

            elif choice == "7":
                result = calc.floor_div(a, b)
                expr = f"{a} // {b}"

            else:
                print("Invalid choice")
                continue

            print("Result:", result)
            calc.save_history(expr, result)

        except ZeroDivisionError as e:
            print("Error:", e)

        except ValueError:
            print("Please enter valid numbers only")


if __name__ == "__main__":
    main()