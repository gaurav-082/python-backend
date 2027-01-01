from day18.database import (
    get_all_accounts,
    create_account,
    create_tables,
    get_account_balance,
    deposit_money,
    withdraw_money,
    transfer_money,
    get_transaction_history
)


def display_menu():
     
    print("\n========== BANK TRANSACTION MANAGEMENT SYSTEM ==========\n")
    print("1. Create Account")
    print("2. View All Accounts")
    print("3. Check Account Balance")
    print("4. Deposit Money")
    print("5. Withdraw Money")
    print("6. Transfer Money")
    print("7. View Transaction History")
    print("8. Exit\n")

def display_account(account):

    account_id, account_holder, balance = account
    print(f"Account ID: {account_id}")
    print(f"Account Holder Name: {account_holder}")
    print(f"Balance: ₹{balance:,.2f}")
def main():

    create_tables()

    while True:
        display_menu()

        try:
            user_choice = int(input("Enter your choice:"))
            print()

            if user_choice == 8:
                print("Exiting  Bank Transaction Management System")
                break
            elif user_choice in range(1,8):

                if user_choice == 1:
                    create_account()

                elif user_choice == 2:
                    account_data = get_all_accounts()

                    if not account_data:
                        print("\nThere is no records in the database")
                    else:

                        for account in account_data:
            
                            display_account(account)
                            print("-"*30)

                elif user_choice == 3:
                    try:
                        account_id = int(input("Enter the account id: "))

                        result = get_account_balance(account_id)

                        if result is None:
                            print("Account Id does not exist.")
                        else:
                            print(f"Balance of Account ID {account_id} is ₹{result:.2f}")
                    except ValueError:
                        print("Please enter account number in the correct format.")

                elif user_choice == 4:
                    try:
                        account_id = int(input("Enter Account ID: "))
                        amount = float(input("Enter the amount: ₹"))
                        deposit_money(account_id,amount)
                    except ValueError:
                        print("Enter the value in the correct format.")

                elif user_choice == 5:
                    try:
                        account_id = int(input("Enter Account ID: "))
                        amount = float(input("Enter the amount: ₹"))
                        withdraw_money(account_id,amount)
                    except ValueError:
                        print("Enter the value in the correct format.")                    

                elif user_choice == 6:
                    try:
                        sender_id = int(input("Enter Sender Account ID: "))
                        amount = float(input("Enter the amount: ₹"))
                        receiver_id = int(input("Enter Receiver Account ID: "))
                        transfer_money(sender_id, receiver_id, amount)
                    except ValueError:
                        print("Enter the value in the correct format.")

                elif user_choice == 7:
                    try:
                        account_id = int(input("Enter Account ID: "))
                        transaction_data = get_transaction_history(account_id)

                        if not transaction_data:
                            print(f"There is no transaction history for Account ID {account_id}.")
                        else:
                            print(f"Transaction History of Account ID {account_id}:")
                            for transaction in transaction_data:
                                transaction_id, account_id, transaction_type, amount, description, transaction_date = transaction

                                print(f"Transaction ID: {transaction_id}")
                                print(f"Account ID: {account_id}")
                                print(f"Transaction Type: {transaction_type}")
                                print(f"Amount: ₹{amount:.2f}")
                                print(f"Description: {description}")
                                print(f"Transaction Date: {transaction_date}")
                                print("-"*30)
                                
                    except ValueError:
                        print("Enter the value in the correct format.")

            else:
                print("Please select from given menu.")

        except ValueError:
            print("Invalid input. Please enter a number.")        

if __name__ == "__main__":
    main()

   
    
