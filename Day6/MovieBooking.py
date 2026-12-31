print("Welcome to movie booking application")
print("1.Deulband 2 - 220 Rs")
print("2. Sant Tukaram - 120 Rs")
print("3.Sant Dyneshwaranchi Gatha - 80 Rs")
print("4.Sant Eaiknath - 150 Rs")

choice = int(input("Enter your choice 1 to 4"))
movieName = ""
ticketprice = ""
ticketqty = ""
totalprice = ""
discount = ""

percentage =""
if choice == 1:
    movieName = "Deulband 2"
    ticketprice = 220
    ticketqty = int(input("Enter Ticket qty"))
    totalprice = ticketqty * ticketprice
    if totalprice > 1000:
        discount = totalprice * 0.10
        totalprice = totalprice -discount
        percentage = "10%"

    elif totalprice>500:
        discount = totalprice * 0.05
        totalprice = totalprice - discount
        percentage = "5%"

    else:
        print("No Discount")
        totalprice = totalprice
        percentage = "0%"

elif choice == 2:
    movieName = "Sant Tukaram"
    ticketprice = 120
    ticketqty = int(input("Enter Ticket qty"))
    totalprice = ticketqty * ticketprice
    if totalprice > 1000:
        discount = totalprice * 0.10
        totalprice = totalprice -discount
        percentage = "10%"

    elif totalprice>500:
        discount = totalprice * 0.05
        totalprice = totalprice - discount
        percentage = "5%"

    else:
        print("No Discount")
        totalprice = totalprice
        percentage = "0%"        

elif choice == 3:
    movieName = "Sant Dyneshwaranchi Ghatha"
    ticketprice = 80
    ticketqty = int(input("Enter Ticket qty"))
    totalprice = ticketqty * ticketprice
    if totalprice > 1000:
        discount = totalprice * 0.10
        totalprice = totalprice -discount
        percentage = "10%"

    elif totalprice>500:
        discount = totalprice * 0.05
        totalprice = totalprice - discount
        percentage = "5%"

    else:
        print("No Discount")
        totalprice = totalprice
        percentage = "0%"

elif choice == 4:
    movieName = "Sant Eaiknath"
    ticketprice = 150
    ticketqty = int(input("Enter Ticket qty"))
    totalprice = ticketqty * ticketprice
    if totalprice > 1000:
        discount = totalprice * 0.10
        totalprice = totalprice -discount
        percentage = "10%"

    elif totalprice>500:
        discount = totalprice * 0.05
        totalprice = totalprice - discount
        percentage = "5%"

    else:
        print("No Discount")
        totalprice = totalprice
        percentage = "0%"

else:
    print("Invalid choice")


print("======Bill======")
print("Movie Name :", movieName)
print("Ticketprice :", ticketprice)
print("Ticket Qty :", ticketqty)
print("Discount :", discount, "Rs", percentage)
print("Total price :", totalprice)

