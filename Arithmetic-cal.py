import re
import math


# =========================
# TOKENIZER
# =========================
def tokenize(expression):
    token_spec = r"\d+\.?\d*|[()+\-*/^]"
    tokens = re.findall(token_spec, expression.replace(" ", ""))
    return tokens


# =========================
# PARSER (Shunting Yard Algorithm)
# Converts infix → postfix (RPN)
# =========================
def to_rpn(tokens):
    precedence = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "^": 3
    }

    output = []
    stack = []

    for token in tokens:
        if re.match(r"\d", token):  # number
            output.append(float(token))

        elif token in precedence:
            while (stack and stack[-1] in precedence and
                   precedence[stack[-1]] >= precedence[token]):
                output.append(stack.pop())
            stack.append(token)

        elif token == "(":
            stack.append(token)

        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()

    while stack:
        output.append(stack.pop())

    return output


# =========================
# EVALUATOR (RPN Execution)
# =========================
def evaluate_rpn(rpn):
    stack = []

    for token in rpn:
        if isinstance(token, float):
            stack.append(token)
        else:
            b = stack.pop()
            a = stack.pop()

            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(a / b)
            elif token == "^":
                stack.append(a ** b)

    return stack[0]


# =========================
# ENGINE
# =========================
def calculate(expression):
    tokens = tokenize(expression)
    rpn = to_rpn(tokens)
    return evaluate_rpn(rpn)


# =========================
# INTERACTIVE SHELL
# =========================
def main():
    print("===== EXPERT LEVEL CALCULATOR ENGINE =====")
    print("Supports: + - * / ^ and parentheses ()")
    print("Type 'exit' to quit\n")

    while True:
        expr = input(">>> ")

        if expr.lower() == "exit":
            break

        try:
            result = calculate(expr)
            print("=", result)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()