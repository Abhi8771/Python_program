balance = 1000
while True:
    print("ATM Menu")
    print("1.Check balance")
    print("2.Deposit cash")
    print("3.Withdraw cash")
    print("4.Exit Menu")

    choice =input("Enter your choice(1-4)")
    if choice=="1":
        print("Your current balance is:",balance)
    elif choice=="2":
        amount=float(input("Enter the amount you wish to deposit"))
        if amount>0:
            balance=balance+amount
            print("deposited amount:",amount)
            print("Your current balance is:",balance)
        else:
            print("Please enter a valid amount")
    elif choice=="3":
        amount=float(input("Please enter a amount you wish to withdraw"))
        if amount > balance:
            print("You have insufficient balance")
        elif amount <=0:
            print("Please enter a valid amount")
        else:
            balance=balance-amount
            print("Withdrawn amount:",amount)
            print("Your current balance is:",balance)
    elif choice=="4":
        print("Thank you for using this ATM")
        break