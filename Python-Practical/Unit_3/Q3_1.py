# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, owner, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number
        self.owner = owner
        self.__balance = float(balance)
        self.transaction_history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = float(new_rate)

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def show_details(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} "
              f"| Balance: Rs. {self.__balance:.2f}")
        print("Transactions:", self.transaction_history)

accounts = {}

while True:
    print("\n1 Create account 2 Deposit 3 Withdraw 4 Transfer")
    print("5 Show account 6 Update interest rate 7 Show total accounts 0 Exit")
    choice = input("Choose: ")

    if choice == "1":
        number = input("New 6-12 digit account number: ")
        if number in accounts:
            print("Account already exists.")
            continue
        try:
            accounts[number] = BankAccount(number, input("Owner name: "),
                                           float(input("Opening balance: ")))
            print("Account created.")
        except ValueError as error:
            print(error)
    elif choice in {"2", "3", "5"}:
        number = input("Account number: ")
        account = accounts.get(number)
        if not account:
            print("Account not found.")
        elif choice == "2":
            account.deposit(float(input("Deposit amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Withdrawal amount: ")))
        else:
            account.show_details()
    elif choice == "4":
        source = accounts.get(input("From account number: "))
        destination = accounts.get(input("To account number: "))
        amount = float(input("Transfer amount: "))
        if source and destination:
            source.transfer(destination, amount)
        else:
            print("One or both accounts not found.")
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New interest rate (%): ")))
        print("Interest rate updated to", BankAccount.interest_rate, "%")
    elif choice == "7":
        print("Total accounts:", BankAccount.total_accounts)
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
