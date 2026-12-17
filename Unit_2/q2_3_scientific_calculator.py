# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []
attempts = 0
successes = 0


def calculate(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b                     # ZeroDivisionError
    if op == "pow": return math.pow(a, b)            # OverflowError possible
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log10(a)             # ValueError for <= 0
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))


MENU = {"1": ("add", 2), "2": ("sub", 2), "3": ("mul", 2), "4": ("div", 2),
        "5": ("pow", 2), "6": ("sqrt", 1), "7": ("log", 1),
        "8": ("sin", 1), "9": ("cos", 1), "10": ("tan", 1)}

while True:
    print("\n1.Add 2.Sub 3.Mul 4.Div 5.Power 6.Sqrt 7.Log10 8.Sin 9.Cos 10.Tan 11.History 0.Exit")
    ch = input("Choice: ").strip()
    if ch == "0":
        break
    if ch == "11":
        print("History:")
        for i, h in enumerate(history, 1):
            print(f"  {i}. {h}")
        continue
    if ch not in MENU:
        print("Invalid choice.")
        continue
    op, arity = MENU[ch]
    attempts += 1
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if arity == 2 else None
        result = calculate(op, a, b)
    except ValueError as e:
        print("ValueError:", e)
    except ZeroDivisionError:
        print("ZeroDivisionError: cannot divide by zero")
    except OverflowError:
        print("OverflowError: result is too large")
    except NegativeSqrtError as e:
        print("NegativeSqrtError:", e)
    else:
        successes += 1
        history.append({"op": op, "a": a, "b": b, "result": result})
        print("Result =", result)
    finally:
        print(f"[Audit] attempted={attempts}, successful={successes}, failed={attempts - successes}")

print("Calculator closed. Total valid calculations:", len(history))
