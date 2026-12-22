# oops ke main 4 pillars

# 1.inheritance
# 2.encapsulation
# 3.abstraction
# 4.polymorphism

# Inheritance :

# Defination: Jab Child class , Parent class kee , properties(variables)
# and Behaviours(methods) ko access krti hai
# use inheritance kahte

# sub class , child class , derrived class
# super class , parent class , base class


# Simple words : Ek class dusre class ke code ko reuse kr skti hai
# bina same code dobara likhe 


# class Parent:
#     def show_parent(self):
#         print("This is parent classs")

# class Child(Parent):
#     def show_child(self):
#         print("This is child class")  

# obj = Child()
# obj2 = Parent()   

# obj.show_parent()
# obj.show_child()



# class Parent:
#     def __init__(self):
#         self.name = "Rahul"
#         self.age = 40

# class Child(Parent):

#     def show_details(self):
#         print("Name :",self.name)
#         print("Age :",self.age)

# obj = Child()
# obj.show_details()







# Types Of Inheritance 

#1. Single Level Inheritance

# One Parent -> One Child


# class Parent:
#     def show_parent(self):
#         print("This is parent classs")

# class Child(Parent):
#     def show_child(self):
#         print("This is child class")  

# obj = Child()
# obj2 = Parent()   

# obj.show_parent()
# obj.show_child()



# Multiple Inheritance 
# Two Parents -> One Child

# class Father:
#     def father_quality(self):
#         print("Father is hardworking")

# class Mother:
#     def mother_quality(self):
#         print("Mother is caring") 

# class Child(Father,Mother):  
#     def child_quality(self):
#         print("Child is smart")  

# obj = Child() 

# obj.child_quality()
# obj.father_quality()
# obj.mother_quality()


# 