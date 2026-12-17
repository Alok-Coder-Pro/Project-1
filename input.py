a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
if(a>=b and a>=c):
    print("first number is greatest",a)
elif(b>=c):
    print("second number is largest",b)
else:
    print("third number is largest",c)