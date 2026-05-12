import pickle
import os
import pathlib

class Account:
    def __init__(self, accNo=0, name="", acc_type="", deposit=0):
        self.accNo = accNo
        self.name = name
        self.type = acc_type
        self.deposit = deposit

    def createAccount(self):
        self.accNo = int(input("Enter the account number: "))
        self.name = input("Enter the account holder name: ")
        self.type = input("Enter the type of account [current/savings]: ")
        self.deposit = int(input("Enter the initial amount (>=500 for savings and >=1000 for current): "))
        print("\nAccount created successfully!")

    def showAccount(self):
        print(f"Account Number: {self.accNo}")
        print(f"Account Holder Name: {self.name}")
        print(f"Type of Account: {self.type}")
        print(f"Balance: {self.deposit}")

    def modifyAccount(self):
        print(f"Modifying Account Number: {self.accNo}")
        self.name = input("New Account Holder Name: ")
        self.type = input("New Account Type: ")
        self.deposit = int(input("New Balance: "))

    def depositAmount(self, amount):
        self.deposit += amount

    def withdrawAmount(self, amount):
        if amount <= self.deposit:
            self.deposit -= amount
        else:
            print("Insufficient balance!")

    def report(self):
        print(f"{self.accNo:<10}{self.name:<20}{self.type:<10}{self.deposit:<10}")

# ---------------- File Handling ---------------- #

def writeAccountsFile(account):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)
    else:
        accounts = []

    accounts.append(account)

    with open("accounts.data", "wb") as outfile:
        pickle.dump(accounts, outfile)

def displayAll():
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)
            print("\nAccount List:")
            for acc in accounts:
                acc.report()
    else:
        print("No records found.")

def deleteAccount(num):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)

        accounts = [acc for acc in accounts if acc.accNo != num]

        with open("accounts.data", "wb") as outfile:
            pickle.dump(accounts, outfile)
        print("Account deleted successfully.")
    else:
        print("No records found.")

def modifyAccount(num):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)

        for acc in accounts:
            if acc.accNo == num:
                acc.modifyAccount()

        with open("accounts.data", "wb") as outfile:
            pickle.dump(accounts, outfile)
        print("Account modified successfully.")
    else:
        print("No records found.")

def depositAndWithdraw(num, option):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)

        for acc in accounts:
            if acc.accNo == num:
                if option == 1:
                    amount = int(input("Enter deposit amount: "))
                    acc.depositAmount(amount)
                    print("Deposit successful.")
                elif option == 2:
                    amount = int(input("Enter withdrawal amount: "))
                    acc.withdrawAmount(amount)

        with open("accounts.data", "wb") as outfile:
            pickle.dump(accounts, outfile)
    else:
        print("No records found.")

def displaySp(num):
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open("accounts.data", "rb") as infile:
            accounts = pickle.load(infile)

        for acc in accounts:
            if acc.accNo == num:
                acc.showAccount()
                return
        print("Account not found.")
    else:
        print("No records found.")

# ---------------- Main Program ---------------- #

def intro():
    print("*******************************************************************")
    print("********************** BANK MANAGEMENT SYSTEM *********************")
    print("*******************************************************************")

def main():
    intro()
    while True:
        print("\nMAIN MENU")
        print("1. NEW ACCOUNT")
        print("2. DEPOSIT AMOUNT")
        print("3. WITHDRAW AMOUNT")
        print("4. BALANCE ENQUIRY")
        print("5. ALL ACCOUNT HOLDER LIST")
        print("6. CLOSE AN ACCOUNT")
        print("7. MODIFY AN ACCOUNT")
        print("8. EXIT")

        choice = input("Select Your Option (1-8): ")

        if choice == "1":
            acc = Account()
            acc.createAccount()
            writeAccountsFile(acc)
        elif choice == "2":
            num = int(input("Enter account number: "))
            depositAndWithdraw(num, 1)
        elif choice == "3":
            num = int(input("Enter account number: "))
            depositAndWithdraw(num, 2)
        elif choice == "4":
            num = int(input("Enter account number: "))
            displaySp(num)
        elif choice == "5":
            displayAll()
        elif choice == "6":
            num = int(input("Enter account number: "))
            deleteAccount(num)
        elif choice == "7":
            num = int(input("Enter account number: "))
            modifyAccount(num)
        elif choice == "8":
            print("Thank you for using the Bank Management System.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()