# Meezan ATM Machine - Python

balance = 10000
correct_pin = 1234
max_attempts = 3
transaction_history = []

def get_number(message, number_type=float):
     """Asks the user for a number and repeats the question on invalid input."""
     while True:
          try:
               return number_type(input(message))
          except ValueError:
               print("Invalid input! Please enter a number only.")

def check_balance():
    print("Your current balance is:", balance)
def withdraw():
     global balance
     ammount = get_number("Enter ammount to withdraw: ")
     if ammount <= 0:
          print("Amount must be greater than 0.")
     elif ammount > balance:
          print("Insufficient Balance!")
     else:
          balance -= ammount
          transaction_history.append(f"withdraw: -{ammount}")
          print("---Transaction Completed Success---")
          print("Please collect your cash. New Balance is: ", balance)

def deposit():
     global balance
     amount = get_number("Enter amount to deposit: ")
     if amount <= 0:
          print("Amount must be greater than 0.")
     else:
          balance += amount
          transaction_history.append(f"Deposit: +{amount}")
          print("---Amount Deposited Successfully---")
          print("New Balance is:", balance)

def transfer():
     global balance
     account_no = input("Enter the recipient's account number: ")
     if not account_no.isdigit() or len(account_no) < 8:
          print("Invalid account number (at least 8 digits required).")
          return
     
     amount = get_number("Enter amount to transfer: ")
     if amount <= 0:
        print("Amount must be greater than 0.")
     elif amount > balance:
        print("Insufficient Balance!")
     else:
        balance -= amount
        transaction_history.append(f"Transfer to {account_no}: -{amount}")
        print(f"---{amount} transferred to account {account_no} successfully---")
        print("New Balance is:", balance)
        
def show_history():
     if not transaction_history:
          print("No transaction yet.")
     else:
          print("---Mini Statement---")
          for item in transaction_history:
               print(item)
               
def login():
     for attempt in range(1, max_attempts + 1):
        pin = get_number("Enter your 4-digit PIN code: ", int)
        if pin == correct_pin:
            print("PIN Accepted. Access Granted.")
            return True
        
        remaining = max_attempts - attempt
        if remaining > 0:
               print(f"Incorrect PIN. {remaining} attempt(s) remaining.")
               print("Your card has been blocked. Please contacet your bank.")
               return False

def main():
     print("---Welcome to the Meezan ATM---")
     
     if not login():
          return

     while True:
          print("\n---Choose Option---")
          print("1. ---Check Balance")
          print("2. Withdraw Money")
          print("3. Deposit Money")
          print("4. Transfer Money")
          print("5. Mini Statement")
          print("6. Exit")

          choice = get_number("Enter Your Choice [1-6]: ", int)

          if choice == 1:
               check_balance()
          elif choice == 2:
               withdraw()
          elif choice == 3:
               deposit()
          elif choice == 4:
               transfer()
          elif choice == 5:
               show_history()
          elif choice == 6:
               print("Thank you for using Meezan ATM. Goodbye!")
               break
          else:
               print("Invalid option! Please choose a number between 1 and 6.")

main()               