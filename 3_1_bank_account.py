# Unit 3 - Question 3.1: Bank Account using Class and Objects
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, name, balance=0):
        if not self.validate_account(account_no):
            raise ValueError("Account number must contain at least 4 digits.")
        self._account_no = account_no
        self.name = name
        self.__balance = float(balance)
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) >= 4

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful.")
        else:
            print("Enter a positive amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrew " + str(amount))
            print("Withdrawal successful.")
        else:
            print("Invalid amount or insufficient balance.")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful.")
        else:
            print("Transfer failed.")

    def show(self):
        print(self.name, "| Account:", self._account_no, "| Balance:", self.__balance)
        print("History:", self.history)

try:
    acc1 = BankAccount(input("Account 1 number: "), input("Account 1 name: "),
                       float(input("Opening balance: ")))
    acc2 = BankAccount(input("Account 2 number: "), input("Account 2 name: "),
                       float(input("Opening balance: ")))

    while True:
        print("\n1.Deposit 2.Withdraw 3.Transfer 4.Show 5.Change interest 0.Exit")
        choice = input("Choose: ")
        if choice == "0":
            break
        elif choice == "1":
            acc1.deposit(float(input("Amount: ")))
        elif choice == "2":
            acc1.withdraw(float(input("Amount: ")))
        elif choice == "3":
            acc1.transfer(acc2, float(input("Amount: ")))
        elif choice == "4":
            acc1.show()
            acc2.show()
            print("Total accounts:", BankAccount.total_accounts)
        elif choice == "5":
            BankAccount.update_interest_rate(float(input("New rate: ")))
            print("Interest rate:", BankAccount.interest_rate)
        else:
            print("Invalid choice.")
except ValueError as e:
    print("Error:", e)
