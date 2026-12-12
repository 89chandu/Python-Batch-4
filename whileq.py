# # # # # # # # # Palindrome

# # # # # # # # num = 121
# # # # # # # # original = num

# # # # # # # # reverse = 0

# # # # # # # # while num > 0:
# # # # # # # #     digit = num % 10
# # # # # # # #     reverse = reverse * 10 + digit
# # # # # # # #     num = num // 10

# # # # # # # # if original == reverse:
# # # # # # # #     print("Palindrome Number")   
# # # # # # # # else:
# # # # # # # #     print("Not A Palindrome")     








# # # # # # # # Check Prime Number 

# # # # # # # # number = 36

# # # # # # # # i = 2
# # # # # # # # is_prime = True

# # # # # # # # if number <= 1:
# # # # # # # #     is_prime = False

# # # # # # # # while i < number:
# # # # # # # #     if number % i == 0:
# # # # # # # #         is_prime = False
# # # # # # # #         break
# # # # # # # #     i = i + 1

# # # # # # # # if is_prime:
# # # # # # # #     print("Prime Number")
# # # # # # # # else:
# # # # # # # #     print("Not a prime number ")    




# # # # # # # # Print all prime numbers from 1 to 100

# # # # # # # # num = 2

# # # # # # # # while num <= 100:
# # # # # # # #     i = 2
# # # # # # # #     while i < num:
# # # # # # # #         if num % i == 0:
# # # # # # # #             break
# # # # # # # #         i = i + 1

# # # # # # # #     if i == num:
# # # # # # # #         print(num,end=" ")
# # # # # # # #     num = num + 1   



# # # # # # # # arm strong
# # # # # # # # aisa number jiske har digit ki power , total digits ke barabar
# # # # # # # # ho aur unka sum original number ke equal ho 

# # # # # # # # 153

# # # # # # # # 1 = 1
# # # # # # # # 5 = 125
# # # # # # # # 3 = 27


# # # # # # # num = 153

# # # # # # # original = num
# # # # # # # temp = num

# # # # # # # total = 0
# # # # # # # count = 0 
# # # # # # # # count nikalne ke liye
# # # # # # # while temp > 0:
# # # # # # #     count = count + 1
# # # # # # #     temp = temp // 10
# # # # # # # temp = num   

# # # # # # # # total nikalne ke liye
# # # # # # # while temp > 0:
# # # # # # #     digit = temp % 10
# # # # # # #     total = total + digit ** count
# # # # # # #     temp = temp // 10

# # # # # # # if 153 == 153:
# # # # # # #     print("Armstrong Number")    
# # # # # # # else:
# # # # # # #     print("Not arm strong number")    



# # # # # # #  LCM - least common multiple

# # # # # # # example : 4 and 6

# # # # # # # multiple 4 : 4 , 8, 12, 16 ,20.....
# # # # # # # multiple 6: 6 , 12 , 18 , 24.....

# # # # # # # 12


# # # # # # # a = 6
# # # # # # # b = 9

# # # # # # # i = 1

# # # # # # # while True:
# # # # # # #     if (a * i) % b == 0:
# # # # # # #         lcm = a * i
# # # # # # #         break
# # # # # # #     i = i + 1

# # # # # # # print("LCM",lcm)


# # # # # # # ex: 12 and 18

# # # # # # # factors 12 : 1,2,3,4,6,12
# # # # # # # factorrs 18 : 1,2,3,6,9,18

# # # # # # # hcf = 6


# # # # # # a = 12 
# # # # # # b = 18

# # # # # # i = 1

# # # # # # hcf = 1

# # # # # # while i <= a and i <= b:

# # # # # #     if a % i == 0 and b % i == 0:
# # # # # #         hcf = i
# # # # # #         # print(hcf)

# # # # # #     i = i + 1   

# # # # # # print("HCF",hcf)    






# # # # # a = int(input("Enter your number1 :"))
# # # # # b = int(input("Enter your number2 : "))

# # # # # # a = input("Enter your number1 :")
# # # # # # b = input("Enter your number2 : ")

# # # # # print(a + b)





# # # # # number = 55670987007650

# # # # # # count how many zeros are present in a number

# # # # # # print squares from 1 to 20

# # # # # # find the second largest digit in a number

# # # # # # number = 345671





# # # # # Sum of first and last digit

# # # # num = 3456

# # # # last = num % 10

# # # # while num >= 10:
# # # #     num = num // 10

# # # # first = num  
# # # # print("First digit :",first)
# # # # print("Last Digt :",last)
# # # # print("Sum is :",last + first)




# # # # num = 3456

# # # # print(num % 10)

# # # # while num >= 10:

# # # # print( num // 10)





# # # # Second largest digit in number 


# # # # num = 678945

# # # # largest = -1
# # # # second = -1


# # # # while num > 0:
# # # #     digit = num % 10

# # # #     if digit > largest:
# # # #         second = largest
# # # #         largest = digit

# # # #     elif digit > second and digit != largest:
# # # #         second = digit

# # # #     num = num // 10


# # # # if second == -1:
# # # #     print("second largest digit exist nhi krti")  
# # # # else:
# # # #     print("Second larest digit is :",second)   
# # # # 
# # # # 




# # # # Difference Between largest and smallest

# # # # num = 6754921

# # # # largest = 0
# # # # smallest = 9

# # # # while num > 0:
# # # #     digit = num % 10

# # # #     if digit > largest:
# # # #         largest = digit

# # # #     if digit < smallest:
# # # #         smallest = digit    

# # # #     num = num // 10


# # # # print("Largest  :",largest)
# # # # print("smallest :",smallest)

# # # # print("Difference :" ,largest - smallest)




# # # # Sum of even and odd digits 

# # # num = 123456

# # # even_sum = 0
# # # odd_sum = 0

# # # while num > 0:
# # #     digit = num % 10

# # #     if digit % 2 == 0:
# # #         even_sum = even_sum + digit
# # #     else:
# # #         odd_sum = odd_sum + digit

# # #     num = num // 10


# # # print("Even sum :",even_sum)
# # # print("Odd sum :",odd_sum)             



# # num = int(input("Enter your number :"))

# # temp = num
# # original = num

# # count = 0
# # total = 0
# # largest = 0
# # even_count = 0
# # reverse = 0

# # while temp > 0:
# #     digit = temp % 10 #last digit extract

# #     # count total digit
# #     count = count + 1

# #     # sum of digits 
# #     total = total + digit

# #     #find the largest
# #     if digit > largest:
# #         largest = digit

# #     #count even digit
# #     if digit % 2 == 0:
# #         even_count = even_count + 1

# #     #reverse number 
# #     reverse = reverse * 10 + digit 


# #     # remove then last digit
# #     temp = temp // 10 


# # print("Total digits:",count) 
# # print("sum of digits:",total) 
# # print("Largest digit:",largest) 
# # print("even digits count:",even_count) 
# # print("reverse  number:",reverse)   
# # 



# # Frequency Of A Digit In Number 

num = int(input("Enter your number :"))
search = int(input("Enter digit to check :"))

count = 0

while num > 0:

    digit = num % 10

    if digit == search:
        count = count + 1

    num = num // 10

print("Frequency :",count)        








# num = 153

# 1 = 1
# 5 = 125
# 3 = 27





# num = 121

# reverse = 321


a = int(input("Enter value of a :"))
b = int(input("Enter value of b :"))
print(a + b)
