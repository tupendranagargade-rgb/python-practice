# Exception :

# Exception ek runtime error hai 
# jo program exectruction ko rokta h 

# a = int(input("Enter your number "))
# b = int(input("Enter your number "))

# result = a / b

# print(result)



# try and except 

# 1. Zero division error 

# try:
#     a = 10
#     b = 0

#     result = a / b

# except:
#     print("Something Went Wrong ") 

# print("Program completed")       


# 2. Value Error

# jab ham kisi invalid value ko convert krne ka try krte hai

# num = int("hello")

# print(num)

# try:
#     num = int("hello")
#     print(num)

# except:
#     print("Please enter a valid number")    


# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:")) 

#     print(a/b) 

# except ValueError:
#     print("Please enter numbers only")

# except ZeroDivisionError:
#     print("Cannot devide by zero")          


# else block
# else block tab execute hota hai jab , 
# try me koi exception nhi hota hai

# try:
#     a = 10 
#     b = 2
#     result = a / b
# except:
#     print("Cannot devide by zero") 
# else:
#     print("Result", result)      




# finally block

# finally block hmesha execute hoga ,
# chahe error aaye ya na aaye 

# try:
#     a = 20
#     b = 2
#     result = a / b
# except:
#     print("Cannot devide by zero") 
# else:
#     print("Result", result)
# finally:
#     print("Program execution pura ho gya")



# try:
#     risky 
# except:
#     error handling
# else:
#     executes if no error
# finally:
#     always executes            



# raise :

# raise ka use krke ham manually Exception generate kr skte h 

# age = 15

# if age < 18:
#     raise ValueError("You are not eligible")

# print("you are eligible")



# ATM Withdrawl

try:
    balance = 5000

    amount = int(input("Enter withdrawl amount"))


    if amount > balance:
        raise ValueError("Insufficient Balance")

    if amount <= 0:
        raise ValueError("Invalid withdrawl")

    balance = balance- amount

    print("Withdrawl successfull")

    print("Remaining balance: ", balance)

except ValueError as e:
    print("error", e)

finally:
    print("Thank you for using ATM")        