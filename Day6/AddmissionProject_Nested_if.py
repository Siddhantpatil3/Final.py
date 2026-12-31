print("Welcome to MY college")
age=int(input("Enter Your age \n"))
if age >=18 and age<=25:
    print("you are eligiblefor admission")
    marks=int(input("Enter your marks \n"))

    if marks >=90:
        print("You have good scrore")
        print("what is your caste")
        print("1.open")
        print("2.SC/ST")
        print("3.OBC")

        caste=int(input("Choose Yourcaste 1 - 3 \n"))
        if caste ==1:
            print("You need to pay 2 Lakh Rs")
            adharNo = (input("please enter your adhar card details \n"))

            if len(adharNo)==12:
                print("valid adharcard details")
                print("How you want to pay fees")
                print("1.cash")
                print("2.UPI")
                print("3.Installment")

                c= int(input("Enter your chioce"))

                if c==1:
                    print("cash submitted succesfully  2 lakh Rs Thank You")
                    print("Admission success")
                elif c==2:
                    print("UPI payment successfull 2 lakh Rs Thank You")
                    print("Admission success")
                elif c==3:
                    print("First Installment completed Rs.60k")
                    print("Next Installment Rs.50k on 1 tully 2026")
                    print("Admission success")
                else:
                    print("Invalid choice")
            else:
                print("Invalid adhar card details")

        elif caste ==2:
            print("You need to pay 1lakh Rs")

        elif caste ==3:
            print("You need to pay 70k Rs")

        else:
            print("Invalid choice")

    elif marks >=80:
        print("You have good scrore")
        print("what is your caste")
        print("1.open")
        print("2.SC/ST")
        print("3.OBC")
            
        caste=int(input("Choose Yourcaste 1 - 3 \n"))
        if caste ==1:
            print("You need to pay 4 Lakh Rs")
            adharNo = (input("please enter your adhar card details \n"))
            
            if len(adharNo)==12:
                print("valid adharcard details")
                print("How you want to pay fees")
                print("1.cash")
                print("2.UPI")
                print("3.Installment")
            
                c= int(input("Enter your chioce"))
            
                if c==1:
                    print("cash submitted succesfully  4 lakh Rs Thank You")
                    print("Admission success")
                elif c==2:
                    print("UPI payment successfull 4 lakh Rs Thank You")
                    print("Admission success")
                elif c==3:
                    print("First Installment completed Rs.70k")
                    print("Next Installment Rs.70k on 1 tully 2026")
                    print("Admission success")
                else:
                    print("Invalid choice")
            else:
                print("Invalid adhar card details")
    
        elif caste ==2:
            print("You need to pay 1lakh and 50 thousand Rs")
            
        elif caste ==3:
                        print("You need to pay 1lakh Rs")
            
        else:
            print("Invalid choice")

    elif marks >=70:
        print("You have good scrore")
        print("what is your caste")
        print("1.open")
        print("2.SC/ST")
        print("3.OBC")
                        
        caste=int(input("Choose Yourcaste 1 - 3 \n"))
        if caste ==1:
            print("You need to pay 6 Lakh Rs")
            adharNo = (input("please enter your adhar card details \n"))
                        
            if len(adharNo)==12:
                print("valid adharcard details")
                print("How you want to pay fees")
                print("1.cash")
                print("2.UPI")
                print("3.Installment")
                        
                c= int(input("Enter your chioce"))
                        
                if c==1:
                    print("cash submitted succesfully  6 lakh Rs Thank You")
                    print("Admission success")
                elif c==2:
                    print("UPI payment successfull 6 lakh Rs Thank You")
                    print("Admission success")
                elif c==3:
                    print("First Installment completed 1lakh Rs")
                    print("Next Installment 1lakh Rs on 1 tully 2026")
                    print("Admission success")
                else:
                    print("Invalid choice")
            else:
                print("Invalid adhar card details")
                    
        elif caste ==2:
                    print("You need to pay 2lakh Rs")
                        
        elif caste ==3:
                    print("You need to pay 1lakh and 50 thousand Rs")
                        
        else:
            print("Invalid choice")

    elif marks >=50:
            print("You have good scrore")
            print("what is your caste")
            print("1.open")
            print("2.SC/ST")
            print("3.OBC")
                                    
            caste=int(input("Choose Yourcaste 1 - 3 \n"))
            if caste ==1:
                print("You need to pay 10 Lakh Rs")
                adharNo = (input("please enter your adhar card details \n"))
                                    
                if len(adharNo)==12:
                    print("valid adharcard details")
                    print("How you want to pay fees")
                    print("1.cash")
                    print("2.UPI")
                    print("3.Installment")
                                    
                    c= int(input("Enter your chioce"))
                                
                    if c==1:
                        print("cash submitted succesfully  10 lakh Rs Thank You")
                        print("Admission success")
                    elif c==2:
                        print("UPI payment successfull 10 lakh Rs Thank You")
                        print("Admission success")
                    elif c==3:
                        print("First Installment completed Rs.5 lakh Rs")
                        print("Next Installment 5 lakh Rs on 1 tully 2026")
                        print("Admission success")
                    else:
                            print("Invalid choice")
                else:
                    print("Invalid adhar card details")

            elif caste ==2:
                print("You need to pay 6 lakh Rs")
                                    
            elif caste ==3:
                print("You need to pay 4 lakh Rs")
                                    
            else:
                print("Invalid choice")
    else:
        print("Admission Failed")

else:
    print("Not eligible for admission")