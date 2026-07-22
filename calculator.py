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
       return "Cannot divide by Zero"
    return a / b
