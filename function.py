# def add(a,b):
#     return(a+b)
# print(add(5,6))

#def= syntax
# add= function
def student(name, age):
    print(name,age)
student(age=20, name='elisha')
# passing arguments
# arbitary arguments they are used when number of inputs are unknown 

# *arg(arbitary arguments)
def total_marks(*marks):
    print(marks)
    print(sum(marks))
total_marks(50,60,70, 80)   
# give one value or more value you can give (value sita ko matra argument pass garxa )

#  arbitary key words arguments(**kwargs)
def student_info(**data):
    print(data)
student_info(name="elisha", age=23, city="butwal")    
# in kargs we give multiple arguments (key and value sita ko argument pass garxa )

# bill calculate =function
def calculator_bill(price, quantity):
    #item = input("enter item name") 
    total=price*quantity
    if total>5000:
        # dis is total of 10%
        discount=total*0.1
        total= total-discount 
    return total
# function call/ parameter pass
item=input('Enter Item Name')
bill= calculator_bill(1000,6)

print("item name:", item)
print("final bill:", bill)
     
# question: withdraw money function which ask name, balance, amount   
"""
output
welcome: elisha
current:10000
withdraw successful
remaining balance :7000
insuffecient balance
thankyou for banking with us 
"""
"""def withdraw_money(current_balance, amount):
    # input 
    name=input("enter your name:")
    balance= input("enter amount:")"""

#####function is a block of reusable code 
# same line of code repeat nahos vanera function ko use garinxa
# def = define 
#  function ko name lekhane bella ma space hunu hudaiina fo eg calculate sum (calculate_sum)
#  function vanna le euta block ho jasle input/parameter linxa ra output return garxa return euta keyword ho


""" 
function define :
def func_name(parameter1, parameter2, ......):
    # some work
    return val
func_name(arg1, arg2,....)  #function call     

"""
# def withdraw_money(current_balance,withdraw_amount):
#     if withdraw_amount<current_balance:
#         balance=balance-withdraw_amount
#         print("withdraw sucessful")  
#         print("Remaining balanace:", balance)
#     return balance
    
    # else:
    #     print("insuffient balance")

# name="elisha"

# print("welcome:", name)
# print("thank you for banking with us")



def withdraw_money(balance, withdraw_amount):
    name="elisha"
    print("welcome:", name) 
    amount=input("enter amount:")       
    # Check balance
    if withdraw_amount <balance:
        balance = balance - withdraw_amount
        print("withdraw successful")
        print("remaining balance :", balance)
    else:
        withdraw_money>balance
        print("insuffecient balance")
    # amount=input("enter amount:") 
   
    return balance

 
withdraw_money(10000 ,3000)
# name="elisha"
# print("welcome:", name)
print("thank you for banking with us")



# login function
def interface():
    name=input("enter your name:",name)
    password=input("enter your password:", password)
    if pa




    
