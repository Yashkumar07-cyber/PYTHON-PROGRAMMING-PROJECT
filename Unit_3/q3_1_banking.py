# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 3
# Question: 3.1

"""Multi-Account Banking Application"""


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per annum)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 6 digits.")
        self._account_number = account_number    # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- helpers ----
    def _log(self, kind, amount):
        self.history.append((kind, amount, self.__balance))

    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:                       # overdraft protection
            raise ValueError(f"Insufficient funds. Balance: {self.__balance:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = ("TRANSFER-OUT", amount, self.__balance)
        other.history[-1] = ("TRANSFER-IN", amount, other.get_balance())

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    def statement(self):
        print(f"\nStatement for {self.holder} (A/C {self._account_number})")
        print(f"{'Type':<14}{'Amount':>12}{'Balance':>14}")
        for kind, amt, bal in self.history:
            print(f"{kind:<14}{amt:>12.2f}{bal:>14.2f}")

    def __str__(self):
        return f"A/C {self._account_number} | {self.holder:<12} | Balance: {self.__balance:,.2f}"

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 6


accounts = {}


def find(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError(f"Account {number} not found.")
    return accounts[number]


def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement")
        print("6.List all 7.Add interest 8.Change interest rate 0.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                num = input("New 6-digit account number: ").strip()
                if num in accounts:
                    raise ValueError("Account already exists.")
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("Account created.")
            elif choice == "2":
                find().deposit(float(input("Amount: ")))
                print("Deposit successful.")
            elif choice == "3":
                find().withdraw(float(input("Amount: ")))
                print("Withdrawal successful.")
            elif choice == "4":
                src = find("From account: ")
                dst = find("To account  : ")
                src.transfer(dst, float(input("Amount: ")))
                print("Transfer successful.")
            elif choice == "5":
                find().statement()
            elif choice == "6":
                for acc in accounts.values():
                    print(acc)
                print(f"Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
            elif choice == "7":
                for acc in accounts.values():
                    acc.add_interest()
                print("Interest credited to all accounts.")
            elif choice == "8":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print("Rate updated.")
            elif choice == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
