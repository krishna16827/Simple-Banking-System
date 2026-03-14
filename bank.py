# Simple Banking System

accounts = {}

def create_account():
    acc_no = int(input("Enter Account Number: "))
    name = input("Enter Account Holder Name: ")
    balance = float(input("Enter Initial Balance: "))
    
    accounts[acc_no] = {"name": name, "balance": balance}
    print("Account Created Successfully!")

def deposit():
    acc_no = int(input("Enter Account Number: "))
    
    if acc_no in accounts:
        amount = float(input("Enter Amount to Deposit: "))
        accounts[acc_no]["balance"] += amount
        print("Amount Deposited Successfully!")
    else:
        print("Account Not Found")

def withdraw():
    acc_no = int(input("Enter Account Number: "))
    if acc_no in accounts:
        amount = float(input("Enter Amount to Withdraw: "))
        
        if accounts[acc_no]["balance"] >= amount:
            accounts[acc_no]["balance"] -= amount
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance")
    else:
        print("Account Not Found")

def check_balance():
    acc_no = int(input("Enter Account Number: "))
    
    if acc_no in accounts:
        print("Account Holder:", accounts[acc_no]["name"])
        print("Current Balance:", accounts[acc_no]["balance"])
    else:
        print("Account Not Found")

while True:
    print("\n----- Banking System -----")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        check_balance()
    elif choice == "5":
        print("Thank you for using Banking System")
        break
    else:
        print("Invalid Choice")