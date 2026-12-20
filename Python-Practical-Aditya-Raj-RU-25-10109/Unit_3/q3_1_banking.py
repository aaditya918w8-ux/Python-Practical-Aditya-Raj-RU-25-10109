# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per annum)
    MIN_BALANCE = 500           # overdraft protection limit

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits.")
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = float(opening_balance)   # private
        self.transactions = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---------- helpers ----------
    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{stamp} | {kind:<12}| {amount:>10.2f} | Bal: {self.__balance:.2f} {note}")

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    # ---------- operations ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: minimum balance of Rs.{BankAccount.MIN_BALANCE} required.")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Overdraft protection: minimum balance of Rs.{BankAccount.MIN_BALANCE} required.")
        self.__balance -= amount
        other.__balance += amount          # same class, so private access is allowed
        self._log("TRANSFER-OUT", amount, f"-> {other.account_number}")
        other._log("TRANSFER-IN", amount, f"<- {self.account_number}")

    def show_history(self):
        print(f"\nStatement for {self.holder} ({self._account_number})")
        print(*self.transactions, sep="\n")

    def __str__(self):
        return f"{self._account_number} | {self.holder:<12} | Rs.{self.__balance:,.2f}"

    # ---------- class / static ----------
    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8


def find(accounts, number):
    acc = accounts.get(number)
    if acc is None:
        print("  Account not found.")
    return acc


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1 Create account  2 Deposit  3 Withdraw  4 Transfer")
        print("5 Statement  6 Update interest rate  7 List accounts  0 Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "0":
                break
            elif ch == "1":
                num = input("8-digit account number: ").strip()
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("  Account created.")
            elif ch in {"2", "3"}:
                acc = find(accounts, input("Account number: ").strip())
                if acc:
                    amt = float(input("Amount: "))
                    acc.deposit(amt) if ch == "2" else acc.withdraw(amt)
                    print(f"  Done. New balance: Rs.{acc.balance:,.2f}")
            elif ch == "4":
                src = find(accounts, input("From account: ").strip())
                dst = find(accounts, input("To account: ").strip())
                if src and dst:
                    src.transfer(dst, float(input("Amount: ")))
                    print("  Transfer successful.")
            elif ch == "5":
                acc = find(accounts, input("Account number: ").strip())
                if acc:
                    acc.show_history()
            elif ch == "6":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print(f"  Interest rate is now {BankAccount.interest_rate}%")
            elif ch == "7":
                print(*accounts.values(), sep="\n")
                print(f"Total accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
