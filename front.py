accounts = []
starting_acc_number = 1001

print("Welcome to m y personalised Banking Management System")

def find_acc_number(acc_num):
    for acc in accounts:
        if acc["acc_num"] == acc_num:
            return acc
    return None

while True:
    print("\n==== FUEL BANK ====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid choice")
        continue
    