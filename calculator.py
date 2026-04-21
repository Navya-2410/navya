def add(a,b):
    c=a+b
    print(c)
def sub(a,b):
    c=a-b
    print(c)
def mul(a,b):
    c=a*b
    print(c)
def div(a,b):
    c=a/b
    print(c)
def floor(a,b):
    c=a//b
    print(c)
def mod(a,b):
    c=a%b
    print(c)
def expo(a,b):
    c=a**b
    print(c)
a=int(input("enter num1:"))
b=int(input("enter num2:"))
res=input("enter your operator:")
if res=="add":
    add(a,b)
elif res=="sub":
    sub(a,b)
elif res=="mul":
    mul(a,b)
elif res=="div":
    div(a,b)
elif res=="floor":
    floor(a,b)
elif res=="mod":
    mod(a,b)
elif res=="expo":
    expo(a,b)
