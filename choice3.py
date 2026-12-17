import bank_data
def withdrawing_money():
    acc_num = int(input("Enter your account number: "))
    ac = bank_data.find_acc_number(acc_num)

    if ac is None:
        print("Sorry No account found")
        return 

    amount = float(input("Enter the amount you want to withdraw: "))
    ac['balance'] -= amount
    ac["transactions"].append(f"Deposited +{amount} | {ac['balance']}")
    print(f"Deposit Successful! New balance: {ac['balance']}")

    