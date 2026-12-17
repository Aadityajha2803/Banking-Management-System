import bank_data
from choice1 import create_account
from choice2 import depositing_money
from choice3 import withdrawing_money

accounts = []
starting_acc_number = 1001

print("Welcome to my personalised Banking Management System")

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

    if choice == 1:
        create_account()
    elif choice == 2:
        depositing_money()
    elif choice == 3:
        withdrawing_money()
    elif choice == 6:
        print("Thank you for choosing FUEL bank")
        break
