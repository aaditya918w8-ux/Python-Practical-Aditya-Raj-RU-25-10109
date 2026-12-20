# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b                  # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)       # may raise OverflowError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take the square root of a negative number.")
    return math.sqrt(a)


def log10(a): return math.log10(a)           # ValueError for <= 0
def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"1": ("Add", add, "+"), "2": ("Subtract", sub, "-"), "3": ("Multiply", mul, "*"),
          "4": ("Divide", div, "/"), "5": ("Power", power, "^")}
UNARY = {"6": ("Square root", sqrt), "7": ("Log base 10", log10),
         "8": ("sin (degrees)", sin), "9": ("cos (degrees)", cos), "10": ("tan (degrees)", tan)}

history = []
errors = 0


def main():
    global errors
    while True:
        print("\n--- SCIENTIFIC CALCULATOR ---")
        for k, v in {**BINARY, **UNARY}.items():
            print(f"{k:>2}. {v[0]}")
        print(" 0. Exit    H. History")
        choice = input("Choice: ").strip().upper()
        if choice == "0":
            break
        if choice == "H":
            print("History:", *history, sep="\n  ") if history else print("  (empty)")
            continue
        if choice not in BINARY and choice not in UNARY:
            print("Invalid choice.")
            continue

        try:
            a = float(input("Enter first number: "))
            if choice in BINARY:
                b = float(input("Enter second number: "))
                result = BINARY[choice][1](a, b)
                entry = f"{a} {BINARY[choice][2]} {b} = {result}"
            else:
                result = UNARY[choice][1](a)
                entry = f"{UNARY[choice][0]}({a}) = {result}"
        except ValueError as e:
            errors += 1
            print(f"ValueError: invalid input or math domain error ({e}).")
        except ZeroDivisionError:
            errors += 1
            print("ZeroDivisionError: cannot divide by zero.")
        except OverflowError:
            errors += 1
            print("OverflowError: result too large.")
        except NegativeSqrtError as e:
            errors += 1
            print(f"NegativeSqrtError: {e}")
        else:
            print("Result:", result)
            history.append(entry)
        finally:
            print(f"[Audit] Valid calculations: {len(history)} | Errors: {errors}")

    print("\nSession history:")
    for h in history:
        print("  ", h)


if __name__ == "__main__":
    main()
