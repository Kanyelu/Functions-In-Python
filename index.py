def greet(name):
    print("Good Day", name)

greet("Jordan")

def add(x,y):
    return x + y
def subtract(a,e):
    return a - e
def multiply(b, f):
    return b * f
def divide(c,g):
    return c / g
def sqr_root(d):
    return d ** 0.5
num_1 = int(input("Enter number 1"))
num_2 = int(input("Enter number 2"))
print(f"The sum of {num_1} and {num_2} is {add(num_1,num_2)}")
print(f"The subtraction of {num_1} and {num_2} is {subtract(num_1,num_2)}")
print(f"The multiplication of {num_1} and {num_2} is {multiply(num_1,num_2)}")
print(f"The division of {num_1} and {num_2} is {divide(num_1,num_2)}")
print(f"The sqrroot of {num_1} is {sqr_root(num_1)}")