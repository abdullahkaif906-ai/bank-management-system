# Bank Management System

accounts = {}  # dictionary to store all accounts

# Create new account
def newAccount():
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        print("❌ Account already exists!")
        return
    name = input("Enter customer name: ")
    print("Account Types:\n1. Saving\n2. Current\n3. Deposit")
    acc_type = input("Enter account type: ")
    try:
        initial_balance = float(input("Enter initial balance: "))
    except ValueError:
        print("❌ Invalid balance input!")
        return
    
    accounts[acc_no] = {
        "name": name,
        "type": acc_type,
        "balance": initial_balance
    }
    print("✅ Account created successfully!")

# Deposit money
def depositMoney():
    acc_no = input("Enter account number: ")
    if acc_no not in accounts:
        print("❌ Account not found!")
        return
    try:
        deposit_amount = float(input("Enter deposit amount: "))
        accounts[acc_no]["balance"] += deposit_amount
        print("✅ Deposit successful! New Balance:", accounts[acc_no]["balance"])
    except ValueError:
        print("❌ Invalid amount!")

# Withdraw money
def withdraw():
    acc_no = input("Enter account number: ")
    if acc_no not in accounts:
        print("❌ Account not found!")
        return
    try:
        withdraw_amount = float(input("Enter withdrawal amount: "))
        if withdraw_amount > accounts[acc_no]["balance"]:
            print("❌ Insufficient balance!")
        else:
            accounts[acc_no]["balance"] -= withdraw_amount
            print("✅ Withdrawal successful! New Balance:", accounts[acc_no]["balance"])
    except ValueError:
        print("❌ Invalid amount!")

# Transfer money
def transfer_money():
    from_acc = input("Enter sender account number: ")
    to_acc = input("Enter receiver account number: ")
    if from_acc not in accounts or to_acc not in accounts:
        print("❌ One or both accounts not found!")
        return
    try:
        amount = float(input("Enter transfer amount: "))
        if amount > accounts[from_acc]["balance"]:
            print("❌ Insufficient balance in sender account!")
        else:
            accounts[from_acc]["balance"] -= amount
            accounts[to_acc]["balance"] += amount
            print("✅ Transfer successful!")
    except ValueError:
        print("❌ Invalid amount!")

# Check balance
def check_balance():
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        acc = accounts[acc_no]
        print(f"👤 Name: {acc['name']}\n🔢 Account No: {acc_no}\n💰 Balance: {acc['balance']}")
    else:
        print("❌ Account not found!")

# View all accounts
def view_all_accounts():
    if not accounts:
        print("📂 No accounts found!")
        return
    print("========== ALL ACCOUNTS ==========")
    for acc_no, acc in accounts.items():
        print(f"Account No: {acc_no}, Name: {acc['name']}, Type: {acc['type']}, Balance: {acc['balance']}")

# Delete account
def delete_account():
    acc_no = input("Enter account number to delete: ")
    if acc_no in accounts:
        del accounts[acc_no]
        print("✅ Account deleted successfully!")
    else:
        print("❌ Account not found!")

# Main menu loop
def main():
    while True:
        print("\n========== BANK MANAGEMENT SYSTEM ==========")
        print("1. Create New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transfer Money")
        print("6. View All Accounts")
        print("7. Delete Account")
        print("8. Exit")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == "1":
            newAccount()
        elif choice == "2":
            depositMoney()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            transfer_money()
        elif choice == "6":
            view_all_accounts()
        elif choice == "7":
            delete_account()
        elif choice == "8":
            print("👋 Exiting... Thank you!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

# Run program
main()
