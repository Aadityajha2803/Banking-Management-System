import bank_data
def depositing_money():
    acc_num = int(input("Enter your bank account number: "))
    ac = bank_data.find_acc_number(acc_num)

    if ac is None:
        print("Sorry No Account found")
        return

    amount = float(input("Enter the amount you want to deposit: "))
    ac["balance"] += amount
    ac["transactions"].append(f"Deposited +{amount} | {ac['balance']}")
    print(f"Deposit Successful! New balance: {ac['balance']}")


