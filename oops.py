# OOPS 
# Object Oriented Programming

# oops ek programming paradigm hai 
# code likhne ka nya tarika , classes and object ke form me

# class and object 

# class  ??

# class ek design, template, blueprint ,jiski 
# help se object bnaya jata hai

# example : canva design template , ms word ka template

# Object :
# class ki help se bnaya gya actual design 

# Object class ka instace hota hai. 

# class banti hai :
# variables aur functions se milkr


# class Car:
#     brand = "BMW"
#     color = "Black"

#     def start(self):
#         print("Cart Started")

# #object

# # objectname = ClassName() 

# car1 = Car()
# car2 = Car()
# car3 = Car()

# print(car1.brand)
# print(car1.color)

# car1.start()



    






# class Student:
#     name = "Amit"
#     age = 24

#     def exam():
#         print("i can give exam")

# student1 = Student()  
# student2 = Student()
# student3 = Student()






# What is Constructor ???

# Constructor ek special method hai 
# jo object create krte hee
# automaticall call ho jati hai ??

# python me : __init__()

# class Student:

#     def __init__(self):
#         print("Constructor Called")
        
# student1 = Student()

# Types of Constructor
# Default Constructor 
# Constructor with parameter


# class create ho rhi hai
# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# # object create kr rhe hai
# s1 =  Student("Rahul",20)  
# s2 = Student("Amit",24)


# print(s1.name)
# print(s1.age)

# print(s2.name)
# print(s2.age)



# class 
# object
# constructor
# __init__()


# self:

# class Student:

#     def __init__(self,name,age,city):
#         self.name = name
#         self.age = age
#         self.city = city


# self.name = current  object ka name
# self.age = current object ki age

# name = constructor ko milne wala parameter
# age = constructor ko milne wala parameter






# class Mobile:
#     def __init__(self,brand,price,color):

#         self.brand = brand
#         self.price = price
#         self.color = color

#     def show_details(self):
#         print("Brand :",self.brand) 
#         print("Price :",self.price)  
#         print("Color:",self.color)

# iphone17 = Mobile("Apple","124,000","Silver")
# samsung26 = Mobile("Samsung","₹86000","Black")


# samsung26.show_details()
        





# class Employee:

#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

# emp1 = Employee("Rahul",25000)
# emp2 = Employee("Aman",30000)  

# print(emp1.name)
# print(emp2.salary)


           




# Instance Variable Vs Class Variable

# Instance variable :
# instance variable wo variable wo varibale hai jo ,
# har object ke liye sepratelty create hote hai

# mtlb har object kee apni value hoti hai

# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# student1 = Student("Sanjay",20)
# student2 = Student("Aman",24)


# # class Varibale :
# # ye class ke sabhi objects ke liye common hote hai

# class Student:
#     name = "Amit"
#     age = 24










        
# instance Method :

# aisi method jo object ke data ke sath kaam krti hai
# use instance method kaha jata hai ?



# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def show_details(self):

#         print("Name :",self.name)
#         print("Age :",self.age)


# student1 = Student("Sanjay",20)
# student2 = Student("Aman",24)

# student1.show_details()
# student2.show_details()


# class method



# class Student:

#     def __init__(self):
#         name = "rahul"
      

#     def show_details(self):
#         print("Age :",25)


# s1 = Student()  

# s1.show_details()




# @classmethod
# class method aisi method hoti hai jo 
# class variable ke data ko change krti hai

# class Student:

#     school = "ABC School"

#     @classmethod
#     def change_school(cls,new_school):
#         cls.school = new_school


# Student.change_school("XYZ School")

# print(Student.school)





# Static Method :

# @staticmethod

# class Calcultor:

#     @staticmethod
#     def add(a,b):
#         return a + b

# result = Calcultor.add(10,20)
# print(result)


# instance method : self
# class method : cls @classmethod
# static method : @staticmethod




    


    