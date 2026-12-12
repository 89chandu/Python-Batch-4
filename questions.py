# # Menu Driven Calculator

# while True:
#     print("----Menu Calculator----")
#     print("1.Addition")
#     print("2.Substraction")
#     print("3.Multiplication")
#     print("4.Division")
#     print("5.Exit")

#     choice = int(input("Enter Your Choice :"))

#     if choice == 5:
#         print("Calculator Closed")
#         break
#     if choice >= 1 and choice <=4:
#         num1 = int(input("Enter first number :"))
#         num2 = int(input("Enter second number :"))

#         if choice == 1:
#             print("Addition :" , num1 + num2)
#         elif choice == 2:
#             print("Substraction :", num1 - num2)
#         elif choice == 3:
#             print("Multiploication :", num1 * num2)
#         elif choice == 4:
#             print("Division :", num1 / num2)
#     else:
#         print("Invalid Choice :")        


# Guess The Number Game

# import random

# secret_number = random.randint(1,10)

# attempts = 3

# while True:

#     if attempts == 0:
#         print("You Lost !")
#         break

#     guess = int(input("enter your guess number"))
#     attempts = attempts - 1
#     if guess < secret_number:
#         print("Too Low ! , try a bigger number")
#         print(f"You have left {attempts} attempts")
#     elif guess > secret_number:
#         print("Too High ! , Try Smaller number") 
#         print(f"You have left {attempts} attempts") 
#     else:
#         print("Congratulations 🎉🎉 ! you guessed correctly")  
#         print("secret number",secret_number)
#         print("Total attempts :",attempts)
#         break     



# 1 to 100 , 

for i in range(1,101):
    if i % 7 == 0:
        print(i)






        # find smallest digit in a number 
        # check number is prime or not
        # find the GCD of two number
        # find LCM of two number 
        # find largest digit in a number 


        




        # # a = 4 , b = 6

        # (4 * 1) % 6 == 
        # (4 * 2) % 6 == 2
        # (4 * 3) % 6 == 0



        

        # a = 12 , b = 18
        # i = 1
        # hcf = 1

        # while 1 <= 12 and 1 <= 18:

        #     12 % 1 == and 18 % 1 == 0








# Question:

# Ek Python program likho jo user se ek positive integer input
# le aur us number ke baare mein ye details print kare:


# Number ke total digits count karo.
# Number ke sabhi digits ka sum calculate karo.
# Largest digit find karo.
# Even digits ki count calculate karo.
# Number Palindrome hai ya nahi, check karo.
