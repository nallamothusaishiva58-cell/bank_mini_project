

import random
class bank:

    print("=========================== welcome to banking application =====================")

    # list_1=[]
    def create_account(self):

        print("============== Welcome to create section ====================")

        self.list_1=[]

        num=int(input("enter the how many deatials you want to store: "))
        for i in range(num): 
            d={}
            d["name"]=input("enter name: ")
            d['phone_number']=input("enter phone number: ")
            d['bank_account_num']=random.randint(11111111111,99999999999)
            d['ifsc_code']='1DF5C6'
            self.list_1.append(d)
        # print(list1)

            print("account is created")
            d['acc_type']=int(input("choose the type of accoubnt 1)zero account 2)savings"))
        
    
            if(d['acc_type']==1):
                print("you have choosen zero account: ")
                # value=input("enter the amount: ")
                while(True):
                    value=int(input("enter the amount: "))
                    if(value>=500): 
                        print('account is created')
                        d['balance_amount']=value 
                        break  
                    else:
                        value=input("enter the amount: ")

            elif(d['acc_type']==2): 
                while(True):
                    value=int(input("enter the amount: "))
                    if(value>=1000): 
                        print('account is created')
                        d['balance_amount']=value 
                        break  
                    else:
                        value=input("enter the amount: ")

            else:
                print("choose correct option")

        print(self.list_1)


    def deposit(self): 

        print("==================== welcome to deposit section ====================")

        acc_no=int(input("enter the account number"))
        flag=False
        for i in self.list_1:
                
                if(i['bank_account_num']==acc_no):
                    amount_deposit=int(input("enter the deposited amount: "))
                    i['balance_amount']+=amount_deposit
                    flag=True
                    break
                else:
                    print("check account number")
        if flag:
             print(self.list_1)

        elif(flag=='False'):
            print('account not found')   

    def with_draw(self):

        print("===================== welcome to with drawn section =======================")

        with_draw_amount=int(input("enter with_draw_amount:"))
        acc_withdraw=int(input("enter acc_withdraw amount: "))
        for i in self.list_1: 
            if(i['bank_account_num']==acc_withdraw and i['balance_amount']>=with_draw_amount):
                i['balance_amount']-=with_draw_amount
                print(self.list_1)
                break 
            elif(i['balance_amount']<=with_draw_amount):
                print("insufient balance")
            else:
                print("enter correct account number")

    def check_balance(self):

        print("===================== welcome to check balance section ===================")

        acc_to_check_balance=int(input("enter account number to check balance: "))
        for i in self.list_1: 
            if(i['bank_account_num']==acc_to_check_balance):
                print(i['balance_amount'])
                break 
            
    def detail(self):

        print("================= welcome to details section ==============")

        acc_details=int(input("enter account number for to known your details: "))
        for j in self.list_1: 
            if(acc_details==j['bank_account_num']):
                print(j)
                break
            else:
                print("enter correct account number")

obj=bank()

print("choose the option you want\n 1)to create acoount\n 2)To deposit amount:\n 3)To Create deposit amount:\n 4)To known your details:\n 5)Exit")
num=int(input("choose the option you want: "))

while(True):
    if(num==1):
        obj.create_account() 
        break 
    elif(num==2):
        obj.deposit()
        break 
    elif(num==3):
        obj.with_draw()
        break 
    elif(num==4): 
        obj.detail()
        break 
    else:
        break 















    










