# ex. no. 1
# num = int(input("enter your number:"))

# if num % 2 == 0:
#     print("even number")

# else:
#     print("odd number")


# ex. no. 2
# age = int(input("enter your age:"))

# if age >= 18:
#     print ("you are eligible")

# else:
#     print("you are not eligible")


# ex. no. 3

# marks = int(input("enter mmarks:"))

# if marks >= 33:
#     print("pass")

# else:
#     print("fail")

# ex no. 4

# num = int(input("enter number:"))

# if num > 0:
#     print("positive number")

# elif num == 0:
#     print("num is zero")    

# else:
#     print("nagative number")

# ex. no. 5

# age = int(input("enter your age:"))

# rth_year = int(input("Enter your birth year: "))

# age = 2026 - birth_year

# print("Your Age:", age)

# if age >= 18:
#     print("You are 18+")

# else: 
#     print("You are below 18")

# if age >= 60:if age >= 18:
#     print("you are eligible to vote")

# else:
#     print("you are not eligible for vote")


# ex. no. 6

# num1 = int(input("enter num1:"))
# num2 = int(input("enter num2:"))

# if num1 > num2:
#     print("num1 is greater then num2")

# elif num1 == num2:
#     print("equal numbers")
# else:
#     print("num2 is grater then num1")



# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))

# print("1. Addition")
# print("2. Subtraction")
# print("3. Multiplication")
# print("4. Division")
# print("5. Floor Division")
# print("6. Modulus")
# print("7. Power")

# choice = int(input("Enter your choice (1-7): "))

# if choice == 1:
#     print("Addition:", num1 + num2)

# elif choice == 2:
#     print("Subtraction:", num1 - num2)

# elif choice == 3:
#     print("Multiplication:", num1 * num2)

# elif choice == 4:
#     if num2 != 0:
#         print("Division:", num1 / num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 5:
#     if num2 != 0:
#         print("Floor Division:", num1 // num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 6:
#     if num2 != 0:
#         print("Modulus:", num1 % num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 7:
#     print("Power:", num1 ** num2)

# else:
#     print("Invalid Choice")



# que. 1


# bi
#     print("You are 60+")

# else:
#     print("You are below 60")


# name = input("Enter Product Name: ")
# price = int(input("Enter Price: "))
# quantity = int(input("Enter Quantity: "))

# total = price * quantity
# discount = total * 10 / 100
# final = total - discount

# print("--- Shopping Bill ---")
# print("Product:", name)
# print("Total Amount:", total)
# print("Discount:", discount)
# print("Final Amount:", final)



# correct_password = "20312031"

# password = input("enter password: ")

# while password != correct_password:
#     print("incorrect password, try again")
#     password = (input("enter your password: "))

# print("login successful")

# Student Grade System

# marks = int(input("enter your marks: "))
# if marks >= 90 and marks <=100:
#     print("A+ Grade")
# elif marks >= 80 and marks <= 89:
#     print("A Grade")
# elif marks >= 70 and marks <=79:
#     print("B Grade")
# elif marks >= 60 and marks <=69:
#     print("C Grade")
# elif marks >= 40 and marks <= 59:
#     print("D Grade")    
# elif marks <= 40 and marks >= 0:
#     print("Fail")
# else:
#     print("Invalid Marks")        



# ATM Withdrawl system


# initial_balance = 10000

# withdrawl_amount = int(input("Enter amount: "))

# if withdrawl_amount <= 0:
#     print("Invalid Amount")

# elif withdrawl_amount % 100 != 0:
#     print("Amount must be multiple of 100")

# elif withdrawl_amount > initial_balance:
#     print("Insufficient Balance")

# else:
#     print("Withdrawal Successful")

#     remaining_balance = initial_balance - withdrawl_amount

#     print("Remaining Balance:", remaining_balance)

# Electricity bill


# units = int(input("Enter electricity units: "))

# if units <= 100:
#     bill = units * 5

# elif units <= 200:
#     bill = (100 * 5) + (units - 100) * 7

# else:
#     bill = (100 * 5) + (100 * 7) + (units - 200) * 10

# print("Total Electricity Bill: ₹", bill)

# break statement
# for i in range (1, 6):
#     if i == 3 :
#        break
#     print(i)



# for i in range (1, 6):
#     if i == 3 or i == 2:
#         continue
#     print(i)
 

# pass statement  :- current chizo ko skip nhi krta condition lgane pr skip krta h

# for i in range(1, 6):
#     if i == 3:
#         pass

#     print(i)



#  login authentication system

# username = "admin"
# password = "python123"

# enter_username = input("Enter username :- ")
# enter_password = input("Enter password :- ")

# if username == enter_username:
#     if password == enter_password:
#         print("Login Successful!")
#     else:
#         print("Invalid Password")
# else:
#     print("Invalid Username")


# movie ticket booking


# age = int(input("enter your age: "))
# tickets = int(input("enter number of ticket: "))

# print("1. morning ticket")
# print("2. evening ticket")

# choise = int(input("enter your choise: "))

# morning_price = 120
# evening_price = 180

# if choise == 1:
#     print("morning ticket")

#     if age < 12:
#         print("Total bill:", (morning_price * 50 / 100) * tickets)

#     elif age >= 60:
#         print("Total bill:", (morning_price * 70 / 100) * tickets)

#     else:
#         print("Total bill:", morning_price * tickets)

# elif choise == 2:
#     print("evening ticket")

#     if age < 12:
#         print("Total bill:", (evening_price * 50 / 100) * tickets)

#     elif age >= 60:
#         print("Total bill:", (evening_price * 70 / 100) * tickets)

#     else:
#         print("Total bill:", evening_price * tickets)

# else:
#     print("invalid choice")




