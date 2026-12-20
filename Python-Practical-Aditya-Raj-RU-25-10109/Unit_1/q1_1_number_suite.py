# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite


def get_positive_int(prompt):
    """Read a positive integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value <= 0:
            print("  Number must be positive.")
            continue
        return value


def prime_factors_and_check(n):
    is_prime = n > 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
    print(f"  {n} is {'a prime' if is_prime else 'not a prime'} number.")

    factors, temp, d = [], n, 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print(f"  Prime factors of {n}: {factors if factors else 'None'}")


def armstrong_palindrome(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an Armstrong' if total == n else 'not an Armstrong'} number.")
    print(f"  {n} is {'a Palindrome' if digits == digits[::-1] else 'not a Palindrome'}.")


def gcd_lcm(a, b):
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid(rows):
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end=" ")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice, try again.")
            continue                       # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                          # exit loop
        elif choice == "1":
            prime_factors_and_check(get_positive_int("Enter a number: "))
        elif choice == "2":
            armstrong_palindrome(get_positive_int("Enter a number: "))
        elif choice == "3":
            gcd_lcm(get_positive_int("First number: "), get_positive_int("Second number: "))
        elif choice == "4":
            pyramid(get_positive_int("Number of rows: "))
        elif choice == "5":
            pass                           # placeholder for a future feature
            print("  Coming soon!")


if __name__ == "__main__":
    main()
