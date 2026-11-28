# Write a Python program to develop a simple Bank Management System using Object-Oriented Programming (OOP).
import os
class BankAccount:
        def __init__(self):
            self.Account_holder_name="Lalit Budhathoki"
            self.Account_number="2748237982338724"
            self.__Initial_blc=90000
        def deposite(self):
            deposite_amount=int(input("Enter the amount you want to deposite:"))
            if deposite_amount>0:
                self.__Initial_blc=self.__Initial_blc+deposite_amount
                print(deposite_amount," is deposite into your account successfully")
            else:
                print("not accepted the negetive value")
            
        def withdraw(self):
            withdrawl_amount=int(input("Enter the amount you want to withdrawl"))
           
            if withdrawl_amount>0 and self.__Initial_blc>=withdrawl_amount:
                self.__Initial_blc=self.__Initial_blc-withdrawl_amount
            else:
                print("invalid amount")
        def check_balance(self):
            print("your current blance is : Rs ",self.__Initial_blc)
obj=BankAccount()
while True:
  
    os.system("clear")
    print("Enter your choice:")
    print("1. Deposite")
    print("2. Withdraw")
    print("3. Check Blance")
    print("4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        obj.deposite()
    elif choice==2:
        obj.withdraw()
    elif choice==3:
        obj.check_balance()
    elif choice==4:
        break
    else: 
        print("Not in option!!")
    input("Press Enter to continue....")