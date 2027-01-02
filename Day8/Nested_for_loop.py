"""
#Even
for i in range(2,101,2):
    print(i)

#odd
for i in range(1,101,2):
    print(i)


#even 
for i in range(1,101):
    if i % 2 ==0:
        print(i)

#odd
for i in range(1,101):
    if i % 2 !=0:
        print(i)


#print the all numbers from 1 to 100 which is divisible by 3 only 
for i in range(1,101):
    if i %3 ==0:
        print(i)


#divisible by 3 and 5 only
for i in range(1,100):
    if i % 3 == 0 and i % 5 == 0 :
        print(i)


#do the sum of 1 to 10 numbers
sum =0
for i in range(1,11):
    sum = sum + i
print("Sum :", sum)


# do the sum of even numbers from 1 to10
sum = 0
for i in range(1,11):
   if i % 2 ==0:
         sum = sum + i
print("Sum :", sum)


# do the sum of odd numbers from 1 to 10
sum = 0
for i in range(1,11):
    if i % 2 != 0:
        sum =sum + i
print("Sum :", sum)


#Multiplication table

num = int(input("Enter the number"))
for i in range(1,11):
    print(num * i)

num = int(input("Enter the number"))
for i in range(1,11):
    print(f"{num} * {i} = {num * i}")

num = int(input("Enter the number"))
if num <=0:
    print("Invalid number")
else:
    for i in range(1,11):
        print(f"{num} * {i} = {num * i}")

"""

for i in range(1,11):
    print("Shri")
    for j in range(1,6):
        print("Ram")

print("================================")

for i in range(1,6):
    for j in range(1,3):
        print(i) 

print("================================")

for i in range(1,6):
    for j in range(1,3):
        print(j)