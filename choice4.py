import bank_data
def check_balance():
    try:
        acc_num = int(input("Enter your bank account number: "))
    except ValueError:
        print("Please enter a valid account number.")
        return

    ac = bank_data.find_acc_number(acc_num)
    if ac is None:
        print("Sorry No account found")
        return

    print(f"Account: {ac['acc_num']} | Name: {ac['name']} | Balance: {ac['balance']}")