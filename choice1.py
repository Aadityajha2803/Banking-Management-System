import bank_data
def create_account():
    name = input("Enter your name: ").strip()
    
    try:
        age = int(input("Enter your age: "))
        deposit = float(input("Enter the amount you want to deposit: "))
    except ValueError:
        print("Enter valid numbers for age and initial deposit.")
        return None

    dob = input("Enter your Date of Birth in the format dd/mm/yyyy: ").strip()

    if deposit < 0:
        print("Deposit amount can not be negative")
        return None

    acc_num = bank_data.starting_account_number
    txns = []
    if deposit > 0:
        txns.append(f"Account opened with {deposit}")

    account = {
        "acc_num": acc_num,
        "name": name,
        "age": age,
        "dob": dob,
        "balance": deposit,
        "transactions": txns,
    }

    bank_data.accounts.append(account)
    bank_data.starting_account_number += 1

    print(f"Your account is created! Your account number is {acc_num}")
    return account