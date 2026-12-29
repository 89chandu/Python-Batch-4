# Encapsulation :
# (Data privacy and security ke liye use hota hai)

# Class ke data ko directly access krne ya modify
# krne se control krna
# encapsulation hai

# Access Modifiers in python :

# Public    - name - sab jagah access ho skta hai
# Protected - _name - Internal/Subclass use convetion
# Private   - __name - ye sirf , usi class me access hota hai

# Public

# class Student:
#     def __init__(self,name):
#         self.name = name
        
# s1 = Student("Rahul")
# print(s1.name)

# Protected

# class Student:
#     def __init__(self):
#         self._name = "Rahul"
        
# s1 = Student()
# print(s1._name)

# Note
# accessible hota hai but agar _name hai 
# to class ke bahar access nhi krna chhaiye




# Private Varibale :

# class Student:
#     def __init__(self):
#         self.__marks = 85

#     def show_marks(self):
#         print(self.__marks)

    
# s1 = Student()

# print(s1.__marks)

        

class BankAccount:

    def __init__(self,balance):
        self.__balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount 
            print("Deposit Successfull") 
            print("Available Balance :",self.__balance)

        else:
            print("Invalid Amount")  

    def withdraw(self,amount):
        if amount <= 0:
            print("Invalid Amount")

        elif amount <= self.__balance:
            self.__balance -= amount

            print("Withdrawl successfull")
            print("Available Balance :",self.__balance)

        else:
            print("Paisa nhi hai ")

    def get_balance(self):
        return self.__balance        


ac1 = BankAccount(1000)
print(ac1.__balance)

# ac1.deposit(1000)



# Getter and Setter Method
# Private variable ko acces and update krne ke liye 
# getter and setter method use hoti hai

# class Student:

#     def __init__(self,marks):
#         self.__marks = marks

#     #getter
#     def get_marks(self):
#         return self.__marks

#     # setter
#     def set_marks(self,marks):
#         if 0 <= marks <=100:
#             self.__marks = marks
#         else:
#             print("Invalid marks")    


# s1 = Student(88)

# s1.set_marks(89)
# print(s1.get_marks())



        






        
