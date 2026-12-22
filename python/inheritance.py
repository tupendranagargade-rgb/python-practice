# oops ke main 4 pillers

# 1. inheritance
# 2. encapsulation
# 3. abstraction
# 4. polymorphism


# 1. Inheritance :-  


# Defination : jab chilld cladd , parent class kee, properties(variables)
# and behaviours(methods) ko access krti hai


# simple word : Ek class dusre class ke code ko reuse kr skti hai
# bina same code dubara likhe


# class Parent:

#     def show_parent(self):
#         print("This is parent class")

# class Child(Parent):

#     def show_details(self):
#         print("This is child class")


# obj = Child()
# obj2 = Parent()

# obj.show_parent
# obj2.show_Child()


# class Parent:
#     def __init__(self):
#         self.name = "Rahul"
#         self.age = 40

# class Child(Parent):     
#        def show_details(self):
#             print("Name :",self.name)
#             print("Age :", self.age)

# obj = Child()
# obj2 = Parent()


# obj.show_Parent()





# Multiple Inhritance
# Two Parent -> One Child

class Father:
    def father_quality(self):
        print("Father is hardworking")

class Mother:
    def mother_quality(self):        
        print("Mother is caring")

class Child(Father,Mother):
    def child_quality(self):
        print("Child is smart")

obj = Child()

obj.child_quality()
obj.father_quality()
obj.mother_quality()     
