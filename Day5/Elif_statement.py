price = int(input("Enter your price"))
if price >=10000:
    print("Discount is 10%")
    Discount = price * 0.10
    price -= Discount
    print("You get 10 % Discount:",Discount)
    print("Final price:", price)
elif price >=5000:
    print("Discount is 5%")
    Discount = price * 0.05
    price -= Discount
    print("You get 5% Discount:",Discount)
    print("Final price:", price)
elif price >=2000:
    print("Discount is 2%")
    Discount = price * 0.02
    price -= Discount
    print("You get 2% Discount:",Discount)
    print("Final price:",price)
else:
    print("No Discount")