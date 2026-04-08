balance = 0.0
KYC = {}

def check_balance():
    print(f"Your Current balance is {balance}")
    print("============================")

def deposit(amount):
    global balance
    if amount > 0:
        balance += amount
        print(f"Amount {amount} deposited successfully")
    else:
        print("Cannot deposit negative or 0 amount")
    print("============================")

def withdraw(amount):
    global balance
    if amount <= 0:
        print("Cannot withdraw negative or 0 amount")
    elif amount > balance:
        print("Cannot withdraw! Insufficient balance")
    else:
        balance -= amount
        print(f"Amount {amount} withdrawn successfully")
    print("============================")

def update_kyc(docs):
    global KYC
    KYC.update(docs)

def check_KYC():
    if len(KYC) == 0:
        print("KYC is not done!")
    else:
        for doc in KYC:
            print(f"{doc}: {KYC[doc]}")
    print("============================")

if __name__ == "__main__":
    print("============================")
    print("Welcome to ABC Bank")
    print("============================")

    while True:
        print("1. Check Your Balance")
        print("2. Deposit an amount")
        print("3. Withdraw an amount")
        print("4. Check your KYC")
        print("5. Update your KYC")
        print("6. Exit")
        print("============================")

        try:
            choice = int(input("Enter your choice (1-6): "))
            print("============================")

            if choice == 1:
                check_balance()

            elif choice == 2:
                amt = float(input("Enter your amount: "))
                deposit(amt)

            elif choice == 3:
                amt = float(input("Enter your amount: "))
                withdraw(amt)

            elif choice == 4:
                check_KYC()

            elif choice == 5:
                docs = {}
                documents = int(input("Enter number of documents: "))
                print("============================")

                for i in range(documents):
                    key = input("Enter document type: ")
                    value = input("Enter document number: ")
                    docs[key] = value

                update_kyc(docs)
                print("KYC updated!")
                print("============================")

            elif choice == 6:
                print("Quitting, Have a Nice Day!")
                break

            else:
                print("Invalid Input!! Re-try")
                print("============================")

        except ValueError:
            print("Please enter valid input (numbers only)")

    print("\nThank you for banking with us!")