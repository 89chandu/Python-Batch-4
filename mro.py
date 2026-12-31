# MRO (Method Resoultion Order)

class Father:
    def show(self):
        print("father class")

class Mother:
    def show(self):
        print("Mother class")   

class Child(Father,Mother):
    pass

obj = Child()

print(Child.mro())


obj.show()


    

# Project: Employee Management System

# Requirements:
# Employee class create karo.
# Employee ka name, ID aur salary store karo.
# Salary ko private variable rakho.
# Salary display karne ke liye method banao.
       