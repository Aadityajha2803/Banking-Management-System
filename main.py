accounts = []
acc_num = 1001

print("Welcome to My Personalised Banking Management System")

def find_account(acc_num):
    for acc in accounts:
        if acc["acc_num"] == acc_num:
            return acc
    return 

while True:
    print("==== FUEL BANK ====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

choice = input("Enter your choice: ")
choice = int(choice)
try:
    choice = int(input("choice: "))
except ValueError:
    print("Please Enter a valid choice")

if choice == 1:
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    dob = input("Enter your DOB in the format dd/mm/yyyy: ")
    dob = int(dob)
    amount = input("Enter your amount: ")
    amount = int(amount)
    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Please enter a valid number.")

account = {
    "name":name,
    "age":age,
    "dob":dob,
    "amount":amount
}
accounts.append(account)
print("Account Created Succesfully!")

if choice == 2:
    acc_num = int(input("Please enter your account number: "))
    amt_add = int(input("Please enter the amount you want to deposit: "))
    