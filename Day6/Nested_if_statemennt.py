"""
if 100 == 100:
    print("outer if")
    if 200 ==300:
        print("Inner if else")
else:
    if 30 == 30:
        print("Java")
        if 10 == 10:
            print("python")
    else:
        print("My name is Ram")
        

bankBalance = 3000
  
print("bankbalance before withdraw :", bankBalance)
withdraw = int(input("Enter withdraw amount"))

if withdraw >0:
    if withdraw <= bankBalance:
        bankBalance -= withdraw
        print("After withdraw bankBlance :", bankBalance)
    else:
        print("Insuficient funds")
else:
    print("Invalid Amount")
    """

Bankbalance = 11000

print("1.Deposit")
print("2.Withdraw")
choice = int(input("Enter your choice"))

if choice ==1:
    print("Bankbalance before deposite :", Bankbalance)
    Deposite = int(input("Enter your Amount"))

    if  Deposite >0:
        Bankbalance += Deposite
        print("Bank after  deposite :", Bankbalance)

elif choice == 2:
    withdraw = int(input("Enter withdraw amount"))
    if withdraw >0:
            print("Bankbalance befroe withdraw :",Bankbalance)
           
            if withdraw <= Bankbalance:
                Bankbalance -= withdraw
                print("Bankbalance after withdraw :", Bankbalance)
            else:
                print("Insuficient funds")
    else:
         print("Invalid Amount")
else:
    print("Invalid choice")
    print("Thank you")