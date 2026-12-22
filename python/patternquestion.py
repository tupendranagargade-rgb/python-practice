# decreasing number sequence

# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1

# for i in range (5,0,-1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()\

# Repeated number pattern

# for i in range(1,5):
#     for j in range(i):
#         print(i, end="")
#     print()

# Starting number change

# 1 2 3 4 5 
# 2 3 4 5 
# 3 4 5
# 4 5
# 5

# for i in range(1,6):
#     for j in range(i,6):
#         print(j, end=" ")
#     print()


# full Pyramid

# n = 4

# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()


# inverted full pyramid

# *********
#  *******
#   *****
#    ***
#     *

# n = 5

# for i in range(n, 0, -1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()


# diamond pattern
# n=4
# n = 4

# for i in range(1, n+1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()

# for i in range(n-1, 0, -1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()

# hollow square pattern

# n = 5

# for i in range(n):
#     for j in range (n):
#         if i == 0 or i ==n - 1 or j == 0 or j == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# hollow right angled triangle

# n = 5

# for i in range(1, n+1):
#     for j in range(1, i+1):
#         if j == 1 or j == i or i == n:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


# floyed's triangle
# 1
# 2 3 
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15

# num = 1

# for i in range(1, 6):
#     for j in range(i):
#         print(num, end=" ")
#         num = num + 1
#     print()


    # binary triangle


# for i in range(1, 6):
#     for j in range (i):
#         print((i + j + 1) % 2,end= " ")
#     print()    




# 6 rows and 6 columns ka star square pattern

# for i in range(6):
#     for j in range(6):
#         print("*", end=" ")
#     print()

# # har row me row number print karna hai


# for i in range(1, 7):
#     for j in range(6):
#         print(i, end=" ")
#     print()



# full pyramid pattern 
# inverted pyramid pattern
# diamond pattern
# hollow diamond pattern


# Hour glass pattern
# upper half
# n = 5 

# for i in range(n, 0, -1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()


# # lower half

# for i in range(2, n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(2*i-1):
#         print("*", end="")
#     print()    




# Butterfly pattern

# n = 5

# # upper half
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print("*", end="")

#     for j in range(2 * (n-i)):
#         print(" " , end= "")

#     for j in range(1, n+1):
#         print("*", end='')

#     print()    


# # lower half

# for i in range(n, 0, -1):
#     for j in range(1, n+1):
#         print("*", end="")

#     for j in range(2 * (n-i)):
#         print(" ", end= "")       

#     for j in range(i):
#         print("*", end='')  

#     print(0)    






#     # 1 se 100 tk series me 7 se dicisible number ko print krna h
#     #  menu driwen calculater
#     # guess the number game


# question 2

# while True:
#     print("____Menu Calculator____")
#     print("1.Addition")
#     print("2.Substraction")
#     print("3.Multiplication")
#     print("4.Division")
#     print("5.Exit")

#     choise = int("Eneter Your Choise")

#     if choise  == 5:
#         print("Calculator closed")
#         break
#     if choice >= 1 and choise <=4:
#         num1 = int (input("ENter first number"))















# Guess The Number Game  
# import random

# secret_number = random.randint(1,10)

# attempts = 3

# while True:

#     if attempts == 0:
#         print("You Lost !")
#         break

#     guess = int(input("enter your guess number"))
#     attempts = attempts - 1
#     if guess < secret_number:
#         print("Too Low ! , try a bigger number")
#         print(f"You have left {attempts} attempts")
#     elif guess > secret_number:
#         print("Too High ! , Try Smaller number") 
#         print(f"You have left {attempts} attempts") 
#     else:
#         print("Congratulations 🎉🎉 ! you guessed correctly")  
#         print("secret number",secret_number)
#         print("Total attempts :",attempts)
#         break     



# 

# for i in range(1,10):
#     for j in range(1,i+1):
#         print(chr(64+j), end=" ")
#     print()   
#  


