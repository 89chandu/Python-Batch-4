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
       







class Student:

    def __init__(self,marks):
        self.marks = marks

    def __add__(self, other):
        return self.marks + other.marks   

s1 = Student(80)
s2 = Student(90)

result = s1 + s2
print("Total Marks :",result)








