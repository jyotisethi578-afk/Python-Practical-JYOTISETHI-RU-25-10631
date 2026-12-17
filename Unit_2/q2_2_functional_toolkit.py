# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations_count = 0     # global variable tracking total operations


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


def read_list(prompt):
    return [float(x) for x in input(prompt).split()]


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"      # local scope
    return local_msg


def show_scope():
    local_var = "I am local"
    print("  Inside function:", local_var, "| global operations_count =", operations_count)


while True:
    print("\n===== TOOLKIT =====")
    print("1. Recursive functions\n2. Arguments & scope demo\n3. Lambda/map/filter pipeline\n0. Exit")
    ch = input("Choice: ").strip()
    if ch == "0":
        print("Total operations executed:", operations_count)
        break
    elif ch == "1":
        n = int(input("n for Fibonacci: "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        track()
        f = int(input("n for factorial: "))
        print(f"{f}! =", factorial(f))
        track()
        nums = read_list("List for sum (space separated): ")
        print("Recursive sum:", list_sum(nums))
        track()
        sorted_list = [int(x) for x in input("Sorted list for binary search: ").split()]
        t = int(input("Target: "))
        idx = binary_search(sorted_list, t)
        print("Found at index", idx if idx != -1 else "- not found")
        track()
    elif ch == "2":
        print(greet("Asha"))                                   # default args
        print(greet("Ravi", greeting="Namaste"))               # keyword arg
        print(greet(punctuation="?", name="Meera", greeting="Hi"))
        show_scope()
        print("  Operations so far:", operations_count)
    elif ch == "3":
        data = read_list("Enter numbers: ")
        disc = float(input("Discount % to apply: "))
        no_neg = list(filter(lambda x: x >= 0, data))
        evens = list(filter(lambda x: x % 2 == 0, no_neg))
        discounted = list(map(lambda x: round(x * (1 - disc / 100), 2), no_neg))
        squared = list(map(lambda x: x ** 2, no_neg))
        print("Without negatives:", no_neg)
        print("Evens only       :", evens)
        print(f"After {disc}% discount:", discounted)
        print("Squared values   :", squared)
        track()
    else:
        print("Invalid choice.")
