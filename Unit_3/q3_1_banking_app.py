# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0.0):
        self._acc_no = acc_no               # protected
        self.holder = holder
        self.__balance = balance            # private
        self.history = [f"Account opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def acc_no(self):
        return self._acc_no

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:          # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f})")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = f"Transferred {amount:.2f} to {other.acc_no}"
        other.history[-1] = f"Received {amount:.2f} from {self.acc_no}"

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_acc_no(acc_no):
        return acc_no.isdigit() and len(acc_no) == 6

    def __str__(self):
        return f"[{self._acc_no}] {self.holder} - Balance: {self.__balance:.2f}"


accounts = {}


def get_account(prompt):
    no = input(prompt).strip()
    if no not in accounts:
        raise KeyError(f"Account {no} not found")
    return accounts[no]


while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Details/History "
          "6.Set interest rate 7.List all 0.Exit")
    ch = input("Choice: ").strip()
    try:
        if ch == "0":
            break
        elif ch == "1":
            no = input("New 6-digit account number: ").strip()
            if not BankAccount.validate_acc_no(no):
                print("Invalid account number (must be 6 digits).")
                continue
            if no in accounts:
                print("Account already exists.")
                continue
            holder = input("Holder name: ")
            accounts[no] = BankAccount(no, holder, float(input("Opening balance: ")))
            print("Account created.")
        elif ch == "2":
            get_account("Account no: ").deposit(float(input("Amount: ")))
            print("Deposit successful.")
        elif ch == "3":
            get_account("Account no: ").withdraw(float(input("Amount: ")))
            print("Withdrawal successful.")
        elif ch == "4":
            src = get_account("From account: ")
            dst = get_account("To account: ")
            src.transfer(dst, float(input("Amount: ")))
            print("Transfer successful.")
        elif ch == "5":
            acc = get_account("Account no: ")
            print(acc)
            for h in acc.history:
                print("  -", h)
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
            print("Interest rate is now", BankAccount.interest_rate)
        elif ch == "7":
            for acc in accounts.values():
                print(acc)
            print(f"Total accounts: {BankAccount.total_accounts} | Interest: {BankAccount.interest_rate}%")
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as e:
        print("Error:", e)
