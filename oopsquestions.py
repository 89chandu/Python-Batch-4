class BankAccount:

    def __init__(self,name,balance):
        self.name = name
        self.balance = balance

    def deposit(self,amount):  

        if 3000 > 0: 
            self.balance = self.balance + amount
            print("Amount Deposit Successfully :",self.balance)
        else:
            print("invalid deposit amount") 

    def withdraw(self,amount):

        if 3000 <= 0:
            print("Invalid withdraw amount")
        elif 3000 > self.balance:
            print("Insufficient Balance") 
        else:
            self.balance = self.balance - amount
            print("Withdrawl Succesfully :",amount)
            print("Bacha Hua Paisa :",self.balance)   

    def check_balance(self):
        print("Account Holder :",self.name)
        print("Current Balance :",self.balance)   

# account1 = BankAccount("Rahul",5000) 

# account1.check_balance()

# account1.withdraw(4000)

# account1.check_balance()




        




# DRY RUN

account1 = BankAccount("Rahul",5000) 

# account1.deposit(2000)

account1.withdraw(3000)










