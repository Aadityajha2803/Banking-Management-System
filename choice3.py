import bank_data
def withdrawing_money():
    try:
        acc_num = int(input("Enter your bank account number: "))
        amount = float(input("Enter the amount you want to withdraw: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    ac = bank_data.find_acc_number(acc_num)
    if ac is None:
        print("Sorry No account found")
        return

    if amount <= 0:
        print("Amount must be greater than 0.")
        return

    if amount > ac["balance"]:
        print(f"Insufficient balance. Current balance: {ac['balance']}")
        return

    ac["balance"] -= amount
    ac["transactions"].append(f"Withdrawn -{amount} | Balance: {ac['balance']}")
    print(f"Withdraw Successful! New balance: {ac['balance']}")