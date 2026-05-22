# def check_login(username, password):
  
#     if username=="elisha" and password==1234:
#         print("login successful")
#     else:
#         print("invalid login")

# username = input("enter your username:")
# password = int(input("enter your password:"))  #1234 interger read garna int lekhana parxa

# check_login(username,password)
        


#  electricity bill calculation 
# unit less tha 100 bill unit * 5
# <200= till 100
# >200=100*5 200*8,*10


def calculation_electricitybill(unit, bill):
    if unit<=100:
        bill=unit*5
        print("bill")
    elif  unit<=200:
        bill=(100*5)*+(unit-100)*8
    elif  unit>=200:
        bill=(100*5)+(200*8)*10
    return bill    
print("electricity bill") 
unit=int(input("enter the no of units:"))
bill=calculation_electricitybill
print("the electricity bill:",bill)               
           
# generate otp 
# otp=random.rand int(1000,9999)
# print("your otp is ", otp)


import random

def generate_otp():
    otp = random.randint(1000, 9999)
    return otp

print("Generated OTP:")
print(generate_otp())







