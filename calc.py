def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Cannot divide by zero"
    else:
        return a/b

def calculator():
    print("1.add")
    print("2.subtract")
    print("3.multiply")
    print("4.divide")
    user_input=int(input("Enter your choise(1-4)"))
    if user_input==1:
        number_1=int(input("Enter your first number "))
        number_2=int(input("Enter your second numder"))
        result = add(number_1,number_2)
        print("the addition is ", result)
    elif user_input==2:
        number_1=int(input("Enter your first number "))
        number_2=int(input("Enter your second numder"))
        result = sub(number_1,number_2)
        print("the subtraction is ", result)
    elif user_input==3:
        number_1=int(input("Enter your first number "))
        number_2=int(input("Enter your second numder"))
        result = mul(number_1,number_2)
        print("the multiplication is ", result)
    elif user_input==4:
        number_1=int(input("Enter your first number "))
        number_2=int(input("Enter your second numder"))
        result = div(number_1,number_2)
        print("the div is ", result)
    else:
        print("Invalid input")

calculator()
    


    