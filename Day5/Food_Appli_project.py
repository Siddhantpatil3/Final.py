#Mini project
#Food Delivery Application 

print("Food Delivery application")
print("\n 1.Pizza - 400 Rs")
print("2.Burgar - 220 Rs")
print("3.Pav Bhaji - 180 Rs")
print("4.Vadapav - 40 Rs")
print("5.Puneri Misal - 190 Rs")

oorderName=0
orderprice=0
qty=0
totalprice=0
gst=0
servicecharge=0
deliverycharge=0

choice = int(input("Enter your order what you want"))

if choice==1:
    orderName="Pizza"
    orderprice=400
    qty=int(input("Enter your qty"))
    totalprice=orderprice * qty
    gst= 35
    servicecharge= 25
    deliverycharge= 40
    totalprice = totalprice + gst + servicecharge + deliverycharge

elif choice == 2:
    orderName="Burger"
    orderprice=220
    qty=int(input("Enter your qty"))
    totalprice=orderprice * qty
    gst=19
    sevicecharge=30
    deliverycharge=51
    totalprice= totalprice + gst + servicecharge + deliverycharge

elif choice == 3:
    orderName="Pav Bhaji"
    orderprice=180
    qty=int(input("Enter your qty"))
    totalprice=orderprice * qty
    gst=16
    servicecharge=25
    deliverycharge=59
    totalprice= totalprice + gst + servicecharge + deliverycharge

elif choice ==4:
    orderName="Vadapav"
    orderprice=40
    qty=int(input("Enter your qty"))
    totalprice= orderprice * qty
    gst=4
    servicecharge=16
    deliverycharge=30
    totalprice=totalprice + gst + servicecharge + deliverycharge

elif choice ==5:
    orderName="Puneri Misal"
    orderprice=190
    qty=int(input("Enter your qty"))
    totalprice= orderprice *qty
    gst=30
    servicecharge=20
    deliverycharge=50
    totalprice = totalprice + gst + servicecharge + deliverycharge

else:
    print("No Choice")

print("==========Reciept==========")
print("Order Name      :",orderName)
print("Order Price     :", orderprice)
print("Qty             :",qty)
print("Gst             :",gst)
print("Service Charge  :", servicecharge)
print("Delivery Charge :", deliverycharge)
print("Total Price     :",totalprice)
print("Thank You")
