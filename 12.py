def add(*numbers):
    return sum(numbers)
c=add(1,2)
print(c)

def student_info(**details):     # key word argument using **
    for key,value in details.items():
        print(f"{key}: {value}")
student_info(name="muttu",age=19,course="python")


add=lambda a,b:a+b  
print(add(1,2))

double=lambda x:2*x
print(double(200))


#recursion
def factorial(n):   # find the factorial 
    if n==1:
        return 1
    else:
        return n * factorial(n-1)
print(factorial(5))

def fact(num):
    if num==1:
        return 1
    else:
        return num* fact(num-1)
print(fact(2))


# nested function
def calculate(a,b):
    def add():
        print(a+b)
    def sub():
        print(a-b)
    def mul():
        print(a*b)
    def div():
        print(a/b)
    add()
    sub()
    mul()

calculate(10,20)


mul=lambda a,b:a*b
print(mul(1,6))