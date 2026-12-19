# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 2
# Question: 2.3

"""Fault-Tolerant Scientific Calculator & Logger"""
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []   # in-memory log of valid calculations


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b


def div(a, b):
    return a / b          # may raise ZeroDivisionError


def power(a, b):
    return math.pow(a, b)  # may raise OverflowError / ValueError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a):
    return math.log10(a)   # ValueError if a <= 0


def trig(name, deg):
    rad = math.radians(deg)
    return {"sin": math.sin, "cos": math.cos, "tan": math.tan}[name](rad)


MENU = """
===== SCIENTIFIC CALCULATOR =====
1. Add        2. Subtract   3. Multiply   4. Divide
5. Power      6. Square root 7. Log10
8. sin        9. cos        10. tan
11. Show history              0. Exit"""


def read_number(prompt):
    return float(input(prompt))     # ValueError on bad input


def calculate(choice):
    if choice in ("1", "2", "3", "4", "5"):
        a, b = read_number("First number : "), read_number("Second number: ")
        func = {"1": add, "2": sub, "3": mul, "4": div, "5": power}[choice]
        sym = {"1": "+", "2": "-", "3": "*", "4": "/", "5": "^"}[choice]
        return f"{a} {sym} {b}", func(a, b)
    if choice == "6":
        a = read_number("Number: ")
        return f"sqrt({a})", sqrt(a)
    if choice == "7":
        a = read_number("Number: ")
        return f"log10({a})", log(a)
    if choice in ("8", "9", "10"):
        name = {"8": "sin", "9": "cos", "10": "tan"}[choice]
        a = read_number("Angle in degrees: ")
        return f"{name}({a})", trig(name, a)
    raise KeyError(choice)


def main():
    while True:
        print(MENU)
        choice = input("Choice: ").strip()
        if choice == "0":
            print("Calculator closed.")
            break
        if choice == "11":
            print("\n--- History ---")
            for i, (expr, res) in enumerate(history, 1):
                print(f"{i}. {expr} = {res:.6g}")
            if not history:
                print("(empty)")
            continue
        status = "OK"
        try:
            expr, result = calculate(choice)
        except ValueError as e:
            status = "ValueError"
            print("  Error: invalid input or math domain error ->", e)
        except ZeroDivisionError:
            status = "ZeroDivisionError"
            print("  Error: division by zero is not allowed.")
        except OverflowError:
            status = "OverflowError"
            print("  Error: result is too large.")
        except NegativeSqrtError as e:
            status = "NegativeSqrtError"
            print("  Error:", e)
        except KeyError:
            status = "InvalidChoice"
            print("  Invalid menu choice.")
        else:
            print(f"  Result: {expr} = {result:.6g}")
            history.append((expr, result))
        finally:
            print(f"  [Audit] status={status}, valid calculations so far={len(history)}")


if __name__ == "__main__":
    main()
