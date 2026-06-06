def calculator():
    print("Simple CLI Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit\n")

    while True:
        try:
            expr = input("Enter expression (e.g. 5 + 3): ").strip()
            if expr.lower() == 'quit':
                print("Goodbye!")
                break

            parts = expr.split()
            if len(parts) != 3:
                print("Invalid format. Use: number operator number\n")
                continue

            a, op, b = parts
            a, b = float(a), float(b)

            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                if b == 0:
                    print("Error: Division by zero\n")
                    continue
                result = a / b
            else:
                print(f"Unknown operator: {op}\n")
                continue

            print(f"= {result:g}\n")

        except ValueError:
            print("Invalid numbers. Try again.\n")

if __name__ == "__main__":
    calculator()
    print('hi')