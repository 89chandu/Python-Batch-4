#1. Local Variable
# aisa variavle jo function ke andar create hota au
# and access bjhi function ke andar hee hota ahi

# local scope

name = "Rahul"
def greet():
    name = "Rahul"
    print("Hello",name)

greet()

# 2. Global Variable :
# JO varribale function ke bahar create kiya jatar hai 
# use global variable khte hai



def greet():
    print("Hello",name)

greet()



# global 
# global keyword ke help se , function ke andr aap , global variabl
# e ke valuen ko chnage kr sktre hai

x = 10

def change():
    global x
    x = 20

change()
print(x)

# example 2

x = 10

def change():
    x = 20
    print("Inside" , x)

change()  

print("Outside",x)




# example

# balance = 5000

# def deposit(amount):
#     global balance

#     balance = balance + amount
#     print("Updated Balance :",balance)


# deposit(2000)
# deposit(100)
