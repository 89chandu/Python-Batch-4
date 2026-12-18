# # # Exception :

# # # Exception ek runtime error hai 
# # # jo program execturion ko rokta hai 

# # # x = 3
# # # b = x - 3

# # # a = int(input("enter number "))
# # # b = int(input("enter number "))

# # # result = a / b
# # # print(result)


# # # try and except

# # # 1 . Zero Division Error

# # # try:
# # #     a = 10
# # #     b = 2

# # #     result = a / b
# # #     print(result)
# # # except:
# # #     print("Someting went wrong ")

# # # print("Program completed")        


# # # 2.Value Error
# # # Jab hum kisi invalid value ko
# # #  convert krne ka try krte hai 

# # # num = int("hello")
# # # print(num)

# # # try:
# # #     num = int("hello")
# # #     print(num)
# # # except:
# # #     print("Please enter a valid number ")    






# # # try:
# # #     a = int(input("Enter first number:"))
# # #     b = int(input("Enter second number:"))

# # #     print(a/b)
# # # except ValueError:
# # #     print("Please enter numbers only") 
# # # except ZeroDivisionError:
# # #     print("cannot devide by zero") 



# # # else Block
# # # else block tab execute hota hai jab , 
# # # try me koi exception nhi hota hai 

# # # try:
# # #     a = 10
# # #     b = 2
# # #     result = a / b
# # # except:
# # #     print("Cannot divide by zero")  
# # # else:
# # #     print("Result ",result)         



# # # finally block

# # # finally block humesa execute hota hai , chahe error aaye ya na aaye

# # # try:
# # #     a = 10
# # #     b = 0
# # #     result = a / b
# # #     print(result)
# # # except:
# # #     print("Cannot divide by zero")  
# # # finally:
# # #     print("Program execution pura ho gya !!!")  




# # # try:
# # #     # risky code
# # # except:
# # #     # error handling
# # # else:
# # #     # executes if no error
# # # finally:
# # #     # alway executes    



# # # raise :

# # # raise ka use krke hum manually Exception
# # # generate kr skte

# # age = 15

# # if age < 18:
# #     raise ValueError("Your are not eligible ")

# # print("You are eligible")




# # # ATM Withdrawl 

# # try:
# #     balance = 5000

# #     amount = int(input("Enter withrawl amount"))
# #     if amount > balance:
# #         raise ValueError("Insufficient Balance")
# #     if amount <= 0:
# #         raise ValueError("Invalid withdrawl amount")

# #     balance = balance - amount
# #     print("Withrawl Successsfull")
# #     print("Bacha Hua Paisa :", balance)

# # except ValueError as e:
# #     print("Error :",e) 

# # finally:
# #     print("Thank your for using ATM ")       





# # 1. TypeError

# # a = "Hi"
# # b = "Hello" 

# # print(a + b)

# # 2.NameError

# # age = 33
# # def greet():
# #     age = 33

# # print(age)


# # IndexError

# # numbers = [1,2,3,4,5]

# # print(numbers[7])


# # KeyError

# # student = {
# #     "name" : "Rahul",
# #     "age" :20
# # }

# # print(student["city"])



# # attribute Error
# # Jab hum kisi object ka aisa method acces krne ka try krn rhe hai
# # jo us object ke liye availbale hee nhi hai

# nums = [1,2,3,4,5]


# # append()
# # insert()
# # pop()
# # extend()
# # remove()
# # clear()
# # count()
# # sort()
# # reverse()

# nums.reverse()
# print(nums)





# 6. ModuleNotFoundError

#jab hum aisa Module import krne ka try kr rhe hai 
# jo avaialble hee nhi hai 



# import random

# num = random.randint(1,6)
# print(num)



# ImportError
# Jab module available hai lekin usme , 
# requested name import nhi kr skte hai

# from math import hello



# FileNotFoundError
# Jab hum kisi aisi file ko open krne kee kosis krte hai
# jo exist hee nhi krti hai

file = open("student.txt","r")

data = file.read()
print(data)



# 


