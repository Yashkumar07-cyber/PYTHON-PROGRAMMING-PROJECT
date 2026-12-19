# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 1
# Question: 1.1

"""Menu-Driven Number Theory & Pattern Suite"""


def get_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def option_prime():
    n = get_int("Enter a number (>=2): ", 2)
    print(f"  Prime factors of {n}: {prime_factors(n)}")
    print(f"  {n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def option_armstrong_palindrome():
    n = get_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  Armstrong number : {'Yes' if total == n else 'No'}")
    print(f"  Palindrome       : {'Yes' if digits == digits[::-1] else 'No'}")


def option_gcd_lcm():
    a = get_int("Enter first number (>=1): ", 1)
    b = get_int("Enter second number (>=1): ", 1)
    x, y = a, b
    while y:
        x, y = y, x % y            # Euclid using % operator
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = get_int("Enter number of rows (1-15): ", 1)
    for i in range(1, rows + 1):
        print("  " + " " * (rows - i) * 2, end="")
        for j in range(1, i + 1):
            print(f"{j:<2}", end=" ")
        for j in range(i - 1, 0, -1):
            print(f"{j:<2}", end=" ")
        print()


def option_future():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Coming soon)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            option_future()
            print("  This option is not available yet.")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice, try again.")
            continue


if __name__ == "__main__":
    main()
