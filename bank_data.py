accounts = []
starting_account_number = 1001

def find_acc_number(acc_num):
    for acc in accounts:
        if acc["acc_num"] == acc_num:
            return acc
    return None
