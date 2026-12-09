
from calculator import add, subtract, divide


def calculate(operation, a, b):
    if operation == "add":
        return add(a, b)

    elif operation == "subtract":
        return subtract(a, b)

    elif operation == "divide":
        return divide(a, b)

    else:
        return "Invalid operation"

def execute_user_code(user_input):
    return eval(user_input)

if __name__ == "__main__":
    result = calculate("divide", 10, 0)
    print("Result:", result)
