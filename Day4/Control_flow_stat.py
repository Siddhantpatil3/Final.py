"""
age = int(input("Enter your age"))
if age >=18:
    print("Your are young")
if age < 18:
    print("Your are child")
if age >=40:
    print("Your are old")
  """  
"""
num = int(input("Enter number"))
if num >=0:
    print("Number is possitive")
if num <0:
    print("Number is negative")
"""
"""
num = int(input("Enter any number"))
if num % 2 == 0:
    print("Number is positive")
if num % 2 != 0:
    print("Number is Negative")
    """
"""
# check the number is divisible by 3 as well as 5 or not

num = int(input("Enter any number"))
if num % 3 == 0 and num % 5 == 0:
    print("Both numbers are divisible")
if num % 3 == 0:
    print("Number is divisible by 3 only")
if num % 5 == 0:
    print("Number is divisible by 5 only")


"""

username = (input("Enter your username \n"))
password = (input("Enter your password \n"))
if len(username) >=5:
    print("username is valied :",username)
if len(username) <5:
    print("username is in valied :", username)

if len(password) >=5:
    print("password is valied :", password)
if len(password) <5:
    print("password is invalied :", password)

if username =="siddhant" and password =="siddhant1113":
    print("login success")
if username !="siddhant" or password !="siddhant1113":
    print("login feild")