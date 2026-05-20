#display options
def menu(username_input, password_input, balance):
    username = "123456789"
    password = "password"    
    if(username_input != username):
        print("Invalid username. Please try again.")
    elif(password_input != password):
        if(input() != password):
            print("Invalid password. Please try again.")
    else:
        print("Login successful. Welcome to M4ace Bank!")
        print("""
        1. Make Transfer
        2. Check Balance
        3. Recharge Airtime
        4. Deposit Funds
        5. Withdraw Funds
        6. Check Account Details
        7. Exit """)
    chosen_option(username_input, password_input, balance)

def chosen_option(username_input, password_input, balance):
    option = int(input("Enter your choice: "))
    if option == 1:
        print("You have chosen to make a transfer.")
        amount = float(input("Enter the amount to transfer: "))
        recipient = input("Enter the recipient's name: ")
        if amount > balance or amount <= 0:
            print("Insufficient balance.")
            menu(username_input, password_input, balance)
        balance -= amount
        print(f"Transferring {amount} to {recipient}.")
        print(f"Your new balance is {balance}.")
    elif option == 2:
        print("You have chosen to check your balance.")
        print(f"Your current balance is {balance}.")
        menu(username_input, password_input, balance)
    elif option == 3:
        print("You have chosen to recharge airtime.")
        amount = float(input("Enter the amount to recharge: "))
        if amount <= 0 or amount > balance:
            print("Invalid amount. Please try again.")
            menu(username_input, password_input, balance)
        recipients_number = input("Enter the recipient's phone number: ")
        balance -= amount
        print(f"Recharging {amount} airtime for {recipients_number}.")
        print(f"Your new balance is {balance}.")
    elif option == 4:
        print("You have chosen to deposit funds.")
        amount = float(input("Enter the amount to deposit: "))
        if amount <= 0:
            print("Invalid amount. Please try again.")
            menu(username_input, password_input, balance)
        balance += amount
        print(f"Depositing {amount} to your account.")
        print(f"Your new balance is {balance}.")
        menu(username_input, password_input, balance)
    elif option == 5:
        print("You have chosen to withdraw funds.")
        amount = float(input("Enter the amount to withdraw: "))
        if amount <= 0 or amount > balance:
            print("Invalid amount. Please try again.")
            menu(username_input, password_input, balance)
        balance -= amount
        print(f"Withdrawing {amount} from your account.")
        print(f"Your new balance is {balance}.")
        menu(username_input, password_input, balance)
    elif option == 6:
        print("You have chosen to check account details.")
        print(f"""
              Account Holder: John Doe
              Account Number: 123456789
              Bank: M4ace Bank
              Your balance is {balance}
              """)
    elif option == 5:
        print("Exiting the program. Goodbye!")
        return
    else:
        print("Invalid option. Please try again.")


