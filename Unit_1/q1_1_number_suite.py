# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite


def get_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("  Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("  Invalid input! Enter a whole number.")

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors, d = [], 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    return factors


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


while True:
    print("\n===== NUMBER SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD / LCM")
    print("4. Numeric pyramid pattern")
    print("5. (Coming soon)")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if choice not in ["0", "1", "2", "3", "4", "5"]:
        print("Invalid choice, try again.")
        continue                      # re-prompt on invalid choice

    if choice == "0":
        print("Goodbye!")
        break                         # exit the program

    elif choice == "1":
        n = get_int("Enter a number: ")
        print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")
        print("Prime factors:", prime_factors(n))

    elif choice == "2":
        n = get_int("Enter a number: ")
        digits = str(n)
        power = len(digits)
        arm_sum = sum(int(d) ** power for d in digits)
        print(f"Armstrong: {'Yes' if arm_sum == n else 'No'}")
        print(f"Palindrome: {'Yes' if digits == digits[::-1] else 'No'}")

    elif choice == "3":
        a = get_int("First number: ")
        b = get_int("Second number: ")
        g = gcd(a, b)
        print(f"GCD = {g}, LCM = {a * b // g}")

    elif choice == "4":
        rows = get_int("Number of rows: ")
        for i in range(1, rows + 1):
            print(" " * (rows - i), end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "5":
        pass                          # placeholder for a future option
        print("This option is reserved for a future update.")
