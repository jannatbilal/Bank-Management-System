import csv
class Account:
    def __init__(self,account_no,name,balance):
        self.account_no=account_no
        self.name=name
        self.balance=balance
class Bank_management:
    def __init__(self):
        self.list=[]
        self.load_accounts()
    def load_accounts(self):
        with open("bank account.csv","r") as file:
            reader=csv.DictReader(file)
            for row in reader:
                account=Account(account_no=int(row["account_no"]),name=row["name"],balance=int(row["balance"]))
                self.list.append(account)
    def saved_logs(self):
        # print("saved_logs() is running")
        # print(len(self.list))
        with open("bank account.csv","w",newline="") as file:
            writer=csv.writer(file)
            writer.writerow(["account_no","name","balance"])
            for i in self.list:
                # print(i.account_no,i.name,i.balance)
                writer.writerow([i.account_no,i.name,i.balance])
    def create_account(self):
        try:
            account_no=int(input("enter the account no:"))
            for i in self.list:
                if account_no==i.account_no:
                    print("account no already exist")
                    return
            name=input("enter the account holder name:")
            balance=int(input("enter the account opening balance:"))
            accounts=Account(account_no,name,balance)
            self.list.append(accounts)
            self.saved_logs()
            print("--Account successfully created--")
        except ValueError:
            print("please enter the correct value")
    def view_accounts(self):
        try:
            for i in self.list:
                print("account no:",i.account_no)
                print("the account holder is:",i.name)
                print("the account balance is:",i.balance)
                print("----------------")
        except ValueError:
            print("please enter the correct value")
    def search_account(self):
        try:
            account_no=int(input("enter the account_no:"))
            found=False
            for i in self.list:
                if account_no==i.account_no:
                    print("the account holder is:",i.name)
                    print("the account balance is:",i.balance)
                    found=True
                    print("--Acoount searched completed--")
                    break
            if not found:
                print("account is not available")
        except ValueError:
            print("please enter the correct value")
    def deposit_money(self):
        try:
            account_no=int(input("ener the account no:"))
            amount=int(input("enter the amount to deposit:"))
            found=False
            for i in self.list:
                if account_no==i.account_no:
                    i.balance=i.balance+amount
                    self.saved_logs()
                    found=True
                    print("--Money deposited--")
                    break
            if not found:
                    print("account not found")
        except ValueError:
            print("please enter the correct value")
    def withdraw_money(self):
        try:
            account_no=int(input("enter the account no:"))
            withdraw_money=int(input("enter the money you want to withdraw:"))
            found=False
            for i in self.list:
                if account_no==i.account_no:   
                    if i.balance>=withdraw_money:
                        i.balance=i.balance-withdraw_money
                    else:
                        print("insufficient balance")
                    found=True
                    self.saved_logs()
                    print("Money has been withraw")
                    break
            if not found:
                print("account not found")
        except ValueError:
            print("enter the correct value ") 
    def delete_account(self):
        try:
            account_no=int(input("enter the account no:"))
            found=False
            for i in self.list:
                if account_no==i.account_no:
                    self.list.remove(i)
                    found=True
                    self.saved_logs()
                    print("--Account deleted--")
                    break
            if not found:
                print("id not found")
        except ValueError:
            print("enter the correct value")
data=Bank_management()
while True:
    print("1.create account")
    print("2.view account")
    print("3.search account")
    print("4.deposit money")
    print("5.withdraw money")
    print("6.delete account")
    print("7.exit")
    choice=int(input("enter the choice:"))
    if choice==1:
        data.create_account()
    elif choice==2:
        data.view_accounts()
    elif choice==3:
        data.search_account()
    elif choice==4:
        data.deposit_money()
    elif choice==5:
        data.withdraw_money()
    elif choice==6:
        data.delete_account()
    elif choice==7:
        break
