# object:
# class ki help se bnaya gya actual design

# object class ka instance hota hai

# variable and function se milkar class bnti h 

# class Car:

#     brand = "BMW"
#     color = "Black"

#     def start(self):
#         print("Cart Started")

# object

# objectname = classname()

# car1 = car()
# car2 = car()
# car3 = car()

# print(car1.brand)
# print(car1.color)

# car1.start()

# class Student:

#     name = "Amit"
#     age = 24

# student1 = Student()

# print(student1.name)



# What is constructor ???

# Constructor ek special method hai jo 
# object create krte heee automatic hi call ho jati hai

# python me: __init__()

# class Student:

#     def __init__(self):
#         print("Constructor Called")

# student1 = Student()


# Types of constructors 
# 1. Default Constructor 
# 2. Constructor with parameter

# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# # Object create kr rhe hai

# s1 = Student("Rahul",20)
# s2 = Student("Amit",24)

# print(s1.age)
# print(s1.name)


# print(s2.age)
# print(s2.name)



# Self = 



# class Student:

#     def __init__(self,name,age,city):
#         self.name = name
#         self.age = age
#         self.city = city

# self.name = current object ka name 
# self.age = current object ki age 

# name = constructor ko milne wala parameter
# age = constructor ko milne wala parameter

# class Mobile:

#     def __init__(self,brand,price,color):

#         self.brand = brand
#         self.price = price
#         self.color = color

#     def show_details(self):
#         print("Brand:",self.price)
#         print("Price:",self.price)
#         print("color:",self.color)   

# iphone17 = Mobile("Apple","124,000","Silver")
# samsung26 = Mobile("Samsung","86000", "Black")

# iphone17.show_details()
# samsung26.show_details()


# class Employee:

#     def __init__(self,name,salery):
#         self.name = name
#         self.salary = self.salary


# emp1 = Employee("Satyam",25000)
# emp2 = Employee("Aman",30000)

# print(emp1)
# print(emp2)



# Instance Variable Vs Class Variable

# Instance Variable :
# Instance variable vo variable hote h jo ,
# har object ke liye seperately create hote hai
# matlb har object ki apni value hoti h

# class Student:

#     def _init_(self,name,age):
#         self.name = name
#         self.age = age

# student1 = Student("sagar",20)


# class variable :
# ye class ke sabhi objects ke liye common hote hai 


# class student:
#     name = "amit"
#     age = 34


# Insrtance method 
#  aise method jo object ke data ke sath kaam krti hai
# use instance method kha jata hai

# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def show_details(self):

#         print("Name: ",self.name)
#         print("Age: ",self.age)

# Student1 = Student("Sanjay",20)
# Student2 = Student("Aman",24)         

# Student1.show_details()
# Student2.show_details()


# Class Method

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def show_details(self):
#         print("Age: ",25)

# s1 = Student("Sujal",26)

# s1.show_details()


# @classmethod
# class method aisi method hoti hai jo
# class variable ke data ko change krti hai

# class Student:

#     school = "ABC School"

#     @classmethod
#     def change_school(cls,new_school):
#          cls.school = new_school

# Student.change_school("XYZ School")

# print(Student.school)



# Static method  :
# @staticmethod

class Calculator:

    @staticmethod
    def add(a,b):

        return a + b

result = Calculator.add(10,20)
print(result)
    
    