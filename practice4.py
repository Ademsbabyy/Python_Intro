# Account balance checker
 #  Step 1: input to enter ussd code
 #  Step 2:   display message
 #  Step 3: Input to enter option to check balance
 #  Step 4: display balance



ussd = str(input("Enter *320# to check your options: "))
print("Enter 1 to check balance\nEnter 2 to buy data\nEnter 3 to buy airtime\nEnter 4 to cancel")
balance = int(input("Enter the number of the option you want to choose: "))
print("Your account balance is $405.45")