# # File Handling 

# # Python code likhkr , files ke upar operation perform krna
# # read , write , open ,close , delete

# file = open("example.txt","r")

# # data = file.read()
# data = file.readlines()

# print(data)

# # read()
# # readlines()


# # r = read file
# # w = write file (overwrite )
# # a = append data (end mein add)
# # x = create new file(existing file hai to error aayega) 
# # r+ = read and write
# # w+ = write and read (purana data overwrite)
# # a+ = append and read

# # file = open("example.txt","w")
# # file.write("Hello Students !")
# # file.close()

# # file = open("example.txt","a")
# # file.write("Hello Students !")
# # file.close()


# file = open("doom.txt","w+")
# # data = file.read()
# # print(data)
# file.write("Java")
# # file.seek(0)


# # diifrence 

# # r+ mode 

# # read :read
# # write :write

# # file exist pahle se hona :yes
# # creates new file :no

# # old data remove nhi krta

# # pointer ki position start me 

# # w + mode 


# # read :read
# # write :write

# # file exist pahle se hona :no

# # creates new file :yes

# # old data remove  krta

# # pointer ki position start me 









# a + Mode 

# file = open("d.txt","r+")
# file.write("Hello Students")

# file.seek(0)

# print(file.read())




# x+ mode
# w+ mode
# r+ mode

# create , write , read

# file = open("test4.txt","w")
# file.write("Hello students")
# # file.seek(0)
# # print(file.read())




# example without with

# file = open("demo.txt","r")
# data = file.read()
# print(data)

# file.close()

# with open("demo.txt" , "r") as file2:

#     data = file2.read()
#     print(data)


# flush()
# flushka use buffered data ko
#  file me write krne ke liye hota hai

# file = open("demo.txt","w")

# file.write("hello Python")

# file.flush()
# file.close()


# truncate()
# file size ko limit krne ke kaam me aata hai

# file = open("demo.txt","r+")

# # file.write("hello Python programming")

# file.truncate(8)

# file.close()

