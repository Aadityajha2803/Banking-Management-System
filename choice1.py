import bank_data
def create_account():
    name = input("Enter your name: ")
    
    try:
        age = int(input("Enter your age: "))
        deposit = int(input("Enter the amount you want to deposit: "))
    except ValueError:
        print("Enter valid numbers for age and initial deposit.")
        return None

    dob = input("Enter your Date of Birth in the format dd/mm/yyyy: ")

    if deposit < 0:
        print("Deposit amount can not be negative")
        return None

    history = []
    if deposit > 0:
        history.append(f"Deposit: {deposit:,}")

    account = {
        "acc_num": bank_data.starting_account_number,
        "name": name,
        "age": age,
        "dob": dob,
        "deposit": deposit,
        "transactions": [f"Account opened with {deposit}"]
    }

    return account

    accounts.append(account)
    print(f"Your account is created! Your account number is {starting_account_number}")
    starting_account_number += 1
    