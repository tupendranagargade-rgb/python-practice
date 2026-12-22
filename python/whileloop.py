# i = 1

# while i <= 5:
#     print("Sagar")
#     i = i + 1


# number = 12345

# num = 123
# total = 0

# while num > 0:
#     digit = num % 10
#     total = total + digit
#     num = num // 10

# print("sum of digit:",total)    



# multiplication of numbers

# num = 123
# total = 1

# while num > 0:
#     digit = num % 10
#     total = total * digit
#     num = num // 10

# print("multiplication of digit:",total)    


# number = int(input ("Enter your number"))

# reverse = 0

# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number = number // 10
    
# print("reversed Number :",reverse)


 
# factorial of number


# num = 4! = 4*3*2*1

# num = 4
# fact = 1

# if num < 0:
#     print("factorial nhi nikal skte")
# else:
#     while i <= num:
#         fact = fact * i
#         i = i + 1
#     print ("factorial is :", fact)        








# 1. Count Digit 
# 2. Sum Of Digit
# 3. Product Of Digit 
# 4. Reverse Number
# 5. Palindrone      =    121,131 ,141
# 6. Prime Number    =    7,11,13
# 7. Factorial
# 8. Armstrong
# 9. Perfect Number





# Palindrone

# num = 131
# original = num

# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#     print("Palidrone Number")    
# else:
#     print("Not A Palindrone")



# Check prime number

# number = 97

# i = 2
# is_prime = True

# if number <= 1:
#     is_prime = False

# while i < number:
#     if number % i == 0:
#         is_prime = False
#         break    
#     i = i + 1

# if is_prime:
#     print("Prime Number")   
# else:
#     print('Not A Prime Number')     


# print all prime numbers from 1 to 100

# num = 2
# while num <= 100:

#     i = 2

#     while i < num:
#         if num % i ==0:
#           break

#         i = i + 1

#     if i == num:
#         print(num,end=" ")


#     num = num + 1    



# Arm Strong


# aisa number jiske har digit ki power , total digit ke brabr ho 
# or unka sum original number ke equal ho

# num = 152

# original = num 
# temp = num
# total = 0

# count = 0

# while temp > 0:
#     count = count + 1
#     temp = temp // 10


# temp = num

# while temp > 0:
#     digit = temp % 10
#     total = total + digit ** count
#     temp = temp // 10


# if original == total:
#     print("Armstrong Number")    
# else:
#     print("Not Armstrong Number")



# count the digits of a number
# calculate the sum of all digit   ex 153

# num = 153
# count = 0
# total = 0

# while num > 0:
#     digit = num % 10
#     count = count + 1
#     total = total + digit
#     num = num // 10

# print("count:", count)
# print("sum:", total)

# reverse a given  number 
# find smallest digit in a number
# find largest digit in a number
# check number is prime  or not prime number
#  find a gcd of two number
#  find lcm of two number

# reversed number

# number = 6578
# reverse = 0

# while number > 0:
#     digit = number % 10
#     reverse = reverse * 10 + digit
#     number = number // 10

# print("reversed number",reverse)    

# # smallest digit 
# number = 34455
# smallest = 9

# while number > 0:
#     digit = number % 10

#     if digit < smallest:
#         smallest = digit

#     number = number // 10

# print("smallest digit", smallest)        

# # largest digit 

# number = 57473
# largest = 9

# while number > 0:
#     digit = number % 10
#     if digit <




# LCM - least common multiple

# example : 4 and 6

# multiple 4 : 4, 8, 12, 16, 20.....
# multiple 6 : 6, 12, 16, 24.....

# a = 6
# b = 9

# i = 1

# while True:
#     if (a * i) % b == 0:
#         lcm = a * i
#         break

#     i = i + 1

# print("LCM",lcm)    

# HCF - highest common factor

# ex : 12 and 18

# factors 12: 1,2,3,4,6,12
# factors 18: 1,2,3,6,9,18

# hcf = 6

# a = 12
# b = 18

# i = 1

# hcf = 1

# while i <= a and i <= b:

#     if a % i == 0 and b % i == 0:
#         hcf = i

#     i = i + 1

# print("HCF",hcf)        

# lcm of three number

# a = int(input("enter number 1:"))
# b = int(input("enter number 2:"))
# c = int(input("enter number 3:"))

# lcm = max(a,b,c)

# while True:
#     if lcm % a == 0 and lcm % b == 0 and lcm % c == 0:
#         break
#     lcm += 1

# print("lcm",lcm)    


# hcf of three number

# a = int(input("enter number 1:"))
# b = int(input("enter number 2:"))
# c = int(input("enter number 3:"))

# hcf = min(a,b,c)

# while hcf > 0:
#     if a % hcf == 0 and b % hcf == 0 and c % hcf == 0:
#         break
#     hcf -= 1

# print("hcf",hcf)    


# counting zeros in number
 
# num = int(input("enter number:"))

# count = 0

# while num > 0:
#     digit = num % 10

#     if digit == 0:
#         count += 1

#     num = num // 10

# print("total zeros",count)        



# sum of first and last digit

# num = 3456

# last = num % 10

# while num >= 10:
#     num = num // 10

# first = num
# print("first digit:",first)
# print("last digit:",last)
# print("sum is:",last + first)


# Second Largest digit im number

# num = 678945

# largest = 1
# second = -1

# while num > 0:
#     digit = num % 10

#     if digit > largest:
#         second = largest
#         largest = digit

#     elif digit > second and digit != largest:
#         second = digit

#     num = num // 10

# if second == -1:
#     print("second largest digit exist nhi krti")
# else:
#     print("second largest digit is ",second)


# Difference Between largest and smallest

# num = 6754921

# largest = 0
# smallest = 9

# while num > 0:
#     digit = num % 10

#     if digit > largest:
#         largest = digit

#     if digit < smallest:
#         smallest = digit

#     num = num // 10

# print("largest :",largest)   
# print("smallest :", smallest) 

# print("difference :" ,largest - smallest)


# sum of even and odd digit

# num = 123456

# even_sum = 0
# odd_sum = 0

# while num > 0:
#     digit = num % 10

#     if digit % 2 == 0:
#         even_sum =  even_sum + digit
#     else:
#         odd_sum = odd_sum + digit

#     num // 10

# print("Even sum :",even_sum)            
# print("odd sum :",odd_sum)


# number ke total digit count krna hai
# number ke sabhi digit ka sum calculate krna h
# largest digit find krna h 
# even digit ki count calculate krna h 
# number palidrone h ya nhi check krna h 


# num = int(input("enter your number:"))
# count = 0
# total = 0

# while num > 0:
#     digit = num % 10
#     count = count + 1
#     total = total + digit

#     num = num // 10

# print("count number:", count)
# print("sum of digits:", total)







# num = int(input("Enter your number"))


# temp = num 
# original = num

# count = 0
# total = 0
# largest = 0
# even_count = 0
# reverse =0


# while temp > 0:
#     digit = temp % 10
#     # last digit extract

#     count = count +1
#     # count total digits

#     # sum of digits 
#     total = total+digit

#     #find the largest number 
#     if digit > largest:
#         largest = digit

#         # count even digits
#         if digit % 2 == 0:
#             even_count * 10 + digit

#             #remove then last digit
#             temp = temp // 10
#             print("total digits", count)
#             print("sum of digit", total)
#             print("largest digit",largest )



# Frequency of a digit in number

num = int(input("enter your number :"))
search = int(input("enter your digit to check :"))

count = 0

while num > 0:
    digit = num % 10

    if digit == search:
        count = count + 1

    num = num // 10

print("frequency", count)        
    

 


