# Abstraction :
# unneccessary implemention hide krke ,
# only jaruri info user ko dikhana ,
# abstraction hai

# mtlb : implemention ko hide krna


# Python me abstraction
# Python me abstraction ko implement krne ke liye
# ABC aur abstractmethod use krte hai


# from abc import ABC , abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     pass
    # def sound(self):
    #     print("Dog Barks")

# class Cat(Animal):
#     def sound(self):
#         print("Cat Meow") 


# dog = Dog()
# dog.sound()



# Operator Overloading:
# ka mtlb hai , kee existing operator(+,-,*,/ etc)
#  ko apni classes ke
# objects ke liye custom behaviour dena


# Dunder Method :
# jinke starting me aur ,end me double underscore (__) 
# hota hai use dunder method khte hai


# __init__()
# __str__()
# __add__()
# __len__()
# __eq__()


# class Student:
#     def show(self):
#         print("Hello Student")

# s1 = Student()
# s1.show() 


# class Student:
#     def __init__(self):
#         print("Hello Student")

# s1 = Student()
       


# # 

# class Student:
#     def __init__(self,marks):
#         self.marks = marks

# s1 = Student(80)
# s2 = Student(85)   

# print(s1 + s2)


        






# class Student:

#     def __init__(self,marks):
#         self.marks = marks

#     def __add__(self, other):
#         return self.marks + other.marks   

# s1 = Student(80)
# s2 = Student(90)

# result = s1 + s2
# print("Total Marks :",result)










# class ShoppingCart:

#     def __init__(self,price):
#         self.price = price

#     def __add__(self, other):
#         return ShoppingCart(self.price + other.price)    

# cart1 = ShoppingCart(100)
# cart2 = ShoppingCart(600)


# total = cart1 + cart2

# print("Total Shopping Amount :",total.price)

# # Practice Question :

# # Ek Book class banao, jisme two book objects 
# # ko + operator se add karne par unki prices ka total 
# # ek new Book object mein return ho.




# __str__()
# kisi object ko readable string 
# me represent krne ke liye

# bina __str__() method ke
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

# s1 = Student("Rahul",85)
# print(s1)

# __str__() method ke sath

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def __str__(self):
#         return f"Name : {self.name} , Marks : {self.marks}" 
  

# s1 = Student("Rahul",85)
# print(s1)
        


# __repr__() method
# kisi bhi object ka developer freindly 
# represention return krta hai

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def __repr__(self):
#         return f"Student({self.name} ,{self.marks})"   

# s1 = Student("Rahul",85)
# print(repr(s1))



# __len__() method
# kisi bhi object kee length yaa phir
# total count return krne ke liye hota hai 

nums = [10,20,30,40]
print(len(nums))

class ShoppingCart:

    def __init__(self,products):
        self.products = products

    def __len__(self):
        return len(self.products) 

cart = ShoppingCart(["Laptop","Mobile","Mouse","Keyboard"]) 
print(len(cart))   

        





