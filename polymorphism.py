# Defination :
# Poly + Morphism

# Poly = Many (Bahut sare)
# Morphism = Form (Roop)

# Many Forms
# kisi method ke many forms

# Python me polymorphism ka mtlb hai kee , same method
# name , different differnt classes ke ke liye
# different behave kr skt hai


# Example 

# class Dog:
#     def sound(self):
#         print("Dog Bhokta hai ")
       
# class Cat:
#     def sound(self):
#         print("Cat Meows")
         
# dog1 = Dog()
# cat1 = Cat() 

# dog1.sound()
# cat1.sound()


# Polymorphism with inheritance
# (Method Overriding)

# Jab child class , parent class ke existing method 
# ko apne according redefine krti 
# toh use Method Overriding kahte hai


# class Animal:
#     def sound(self):
#         print("Animal Makes Sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog Barks") 

# class Cat(Animal):
#     def sound(self):
#         print("cat meows")

# animal = Animal()
# dog = Dog()
# cat = Cat()

# animal.sound()
# dog.sound()
# cat.sound()




# Polymorphism with Functions

# class Dog:

#     def sound(self):
#         print("bark")

# class Cat:
#     def sound(self):
#         print("Meow")

# def make_sound(animal):
#     animal.sound()

# dog1 = Dog()
# cat1 = Cat()
# make_sound((dog1))
# make_sound((cat1))













# Polymorphism With Built In Functions

# print(len("Python"))

# print(len([10,20,30]))

# print(len((1,2,3)))



# Method Overloading

# Same class me , same method name , ke multiple methods 
# lekin unke parameter different hona
# method Overloading kahlata hai

# Java - Style Overloading

# class Calculator:
#     def add(self, a):
#         print(a)

#     def add(self,a,b):
#         print(a+b) 

# obj = Calculator()

# obj.add(10)
# obj.add(10,20)

# Method Overloading Using *args
# *kargs


# class Calculator:
#     def add(self,*args):
#         total = 0

#         for num in args:
#             total = total + num
#         print(total) 
        
           
# clc = Calculator()
# clc.add(2)




