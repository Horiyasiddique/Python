balance = 20000
atm_pin = 1234
max_attempt = 3
max_withdrawal = 15000
total_withdrawal = 0
login = False
transactions = []

for i in range(max_attempt):
  user_pin = int(input("Enter the ATM PIN : "))
  print(user_pin)

  if user_pin == atm_pin:
    login = True
    print("Login Successfully")
    break
  else:
    print("Wrong PIN")

if login == False:
  print("Account Blocked")
else:
  for i in range(100):
    print("\n===== SMART ATM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")

    user_choice = int(input("Enter your choice : "))
    if user_choice == 1:
      print("Your Balance is : ", balance)
    elif user_choice == 2:
      print("Deposit Money")
      deposit_money = int(input("Enter the amount you want to deposit : "))
      balance = balance + deposit_money # option 1
      print("Deposit Successful")
      print("Your balance is :",balance)
      transactions.append(f"Deposit {deposit_money}")
      print(transactions)
      # Amount Input -> balance + amount
    elif user_choice == 3:
      print("Withdraw Money")
      withdraw_money = int(input("Enter the amount you want to withdraw :"))
      if withdraw_money <= balance and withdraw_money <= max_withdrawal:
        balance = balance - withdraw_money
        total_withdrawal += withdraw_money
        print("Withdraw Successful")
        print("Your balance is : ", balance)
        transactions.append(f"Withdraw {withdraw_money}")
        print(transactions)
      else:
        print("Insufficient Balance or Limit Hit")

    elif user_choice == 4:

      print("Transaction History")
      for i in transactions:
        print(i)

    elif user_choice == 5:
      print("Exit")
      break
    else:
      print("Invalid Choice")
