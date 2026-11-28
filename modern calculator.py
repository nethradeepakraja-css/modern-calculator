a=float(input("enter a number:"))
b=float(input("enter a number:"))
print("1.addition")
print("2.subtracton")
print("3.multiplication")
print("4.division")
print("5.modulus")
print("6.floor_division")
print("7.exponentiation")
choice=int(input("select an operation(1-7):"))
if choice==1:
    print("addition=",a+b)
elif choice==2:
    print("subtraction=",a-b)
elif choice==3:
    print("multiplication=",a*b)
elif choice==4:
    if b!=0:
        print("division=",a/b)
    else:
        print("division by zero is not allowed")
elif choice==5:
    if b!=0:
        print("modulus=",a%b)
    else:
        print("cannot perform modulus by zero")
elif choice==6:
    if b!=0:
        print("floor_division=",a//b)
    else:
        print("cannot perform floor division by zero")
elif choice==7:
    print("exponentiation=",a**b)
else:
    print("invalid choice")