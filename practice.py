num = int(input("Enter your number"))
total = 0
count = 0
reverse = 0
temp = num 
original = num 
largest = 0

while num > 0:
    num = num %10 
    count = count + 1

num = num // 10

print("Count number",count)

temp = num 

while num > 0 :
    digit = num % 10
    total = total + digit

    num = num //10
print("Total number",total)

temp = num 

while num > 0:
    digit = num % 10 
    reverse=reverse*10+digit
    num=num//10
print("reverse num",reverse)

     
    




