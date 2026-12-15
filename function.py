

# # # # Function  :

# # # # function code ka reusable block hota hai , 
# # # # jo kisi task ko perform karta hai


# # # # syntax

# # # # def function_name():
# # # #     # code


# # # # def greet():
# # # #     print("Hello Students")
# # # #     print("Welcome to Python")

# # # # greet()   



# # # # add two number

# # # # function define
# # # def add(a,b):
# # #     print("Sum :",a + b)
# # #     print("Multiply :",a * b)
# # #     print("Substraction :",a - b)


# # # # function call
# # # add(2,3)  


# # # # types of function

# # # # 1. inbuilt function :
# # # # aise function jo python package me pahle se define hai 
# # # # unhe inbuilt function kaha jata hai
# # # # example : print() , input() ,len() ,type() etc.

# # # # 2. user defined function :
# # # # jo function hum khud bnate hai , mtlb as a user define krte hai use , 
# # # # user define kaha jata hai
# # # # example : greet() , add()


# # # Types of function in User define function 


# # # Without Argument - Without return
# # # es type ke function me koi input nhi dete 
# # # aur function koi value bhi return nhi krta hai 

# # # creating a function
# # def greet():
# #     print("hello students!")

# # #calling a function  
# # greet()    

# # # def - keyword
# # # greet() - function hai
# # # print("hello students!") - function call hone par chalne wala code

# # #  print("hello students!") - ye jaha pr likha gya hai use function ka scope kahte hai



# # # with argument - without return 

# # def add(a,b):
# #     print("Sum",a + b)

# # add(3,4)   

# # # parameter : jab hum function create krte hai , and function () ke andar
# # # jo bhi variable hum pass krte hai unhe
# # # function parameter kaha jata hai


# # # arguments:function call krte waqt function paranthesis me jo value
# # # hum pass krte hai unhe argumments 





# # # functio argument - with return

# # def get_number():
# #     return 100
# # result = get_number


# # get_number(result)


# # # with argument with return

# # def multiply(a,b):
# #     return a * b
# # result = multiply(5,4)

# # print(result)











# # # do numbers me se bda number konsa hain batana hai 

# # def find_max(a,b):
# #     if a > b:
# #         return a
# #     else:
# #         return b 

# # result = find_max(2,5)  

# # print("maximum number is :",result)



# # # print vs return

# # # print() : output display karta hai terminal me
# #  return : value function ke bahar bhejta hai 



# # def multiply(a,b,c,):
# #      print(a * b * c)

# # def multiply(a,b,c,):
# #      return a * b * c     

# # print(multiply(2,6,2))     



# # function : function ek block of code hota hai, jise hum reuse 
# # kar sakte

# # creating a function
# # def calculate():

# #      a = int(input("Enter value of a :"))
# #      b = int(input("Enter value of b :"))

# #      print(a + b)
# #      print(a * b)
# #      print(a - b)
# #      print(a / b)

# # # calling a function
# # calculate()






# # def add(a,b):
# #      print(a + b)

# # def add(a,b):
# #      return a + b 

# # result = add(5,5)
# # print(result)


# # Default Argument

# # def greet(name="Student"):
# #     print("Hello",name)

# # greet("aman")





# # Function kya hota hai ?????



# # def = define

# # function without parameter

# # def add():
# #     a = int(input("enter value of a"))
# #     b = int(input("enter value pf b"))
# #     print(a+b) 

# function create
# def add(a,b):
#     print(a+b)  

# # function call
# add(2,3)




# def functionname():
     # code block





# inbuilt function
# print() , input() , type() , len() , range() , min() , max()

# user defined function
# add()

# types of function

# 1.function without parameter


# def greet():
#     print("Hello Everyone")

# greet()

# 2. function with parameter


# def greet(name):
#     print("Hello",name)

# greet()    


# 3. without argument , with return

# def get_number():
#     return 100

# result = get_number()

# print(result)

# 4. with argumengt with return

# def add(a,b):
#     return a
#     return a + b

# result = add(3,7,6)
# print(result)


# #5. function with default argument

# def greet(name="Guys"):
#     print("Hello",name)

# greet()  

# print(add(2,4))




# 5! = 5*4*3*2*1


# def factorial(num):
#     fact = 1
#     i = 1

#     while i <= num:
#         fact = fact * i
#         i = i + 1

#     return fact  


# result = factorial(6)

# print(result)






# Armstrong Number 

# 153

# num = 3

# 1 = 1
# 5 = 125
# 3 = 27





def is_armstrong(num):

    original = num
    temp = num

    count = 0
    total = 0

    # count digits
    while temp > 0:
        count = count + 1
        temp = temp // 10

    temp = num 

    # calculate armstrong
    while 153 > 0:
        digit = temp % 10 #last digit extract
        total = total + digit ** count

        temp = temp // 10 #remove last digit



    if original == total:
        print("Armstrong number")
    else:
        print("Not ArmStrong Number ")    
        


is_armstrong(152)








# num = 153
# temp = 0
# count = 3

# while 0 > 0:

#     count = 2 + 1
#     temp = 1 // 10
