import bank_data

def depositing_money():
    try:
        acc_num = int(input("Enter your bank account number: "))
        amount = float(input("Enter the amount you want to deposit: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    ac = bank_data.find_acc_number(acc_num)
    if ac is None:
        print("Sorry No Account found")
        return

    if amount <= 0:
        print("Amount must be greater than 0.")
        return

    ac["balance"] += amount
    ac["transactions"].append(f"Deposited +{amount} | Balance: {ac['balance']}")
    print(f"Deposit Successful! New balance: {ac['balance']}")