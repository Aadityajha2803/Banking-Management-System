import bank_data
def show_history():
    try:
        acc_num = int(input("Enter your bank account number: "))
    except ValueError:
        print("Please enter a valid account number.")
        return

    ac = bank_data.find_acc_number(acc_num)
    if ac is None:
        print("Sorry No account found")
        return

    print(f"Transactions for {ac['acc_num']} ({ac['name']}):")
    if len(ac["transactions"]) == 0:
        print("No transactions yet.")
        return

    for entry in ac["transactions"]:
        print("-", entry)