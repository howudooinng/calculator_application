#Creating addition functionality

def add(a, b):
    return a + b

#Creating substraction functionality

def substract(a, b):
    return a - b


#Creating multiplication fucntionality

def multiply(a, b):
    return a * b

#creating division fucntionality and including divide by zero scenario

def divide(a, b):
    if b == 0:
       print("This is not logical")
    else:
       return a / b
