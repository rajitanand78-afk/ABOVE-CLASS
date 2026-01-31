import math

def tan():
    return (math.tan(b))

def cos():
    return (math.cos(c))

def sin():
    return (math.sin(d))

print("1. TAN")
print("2. COS")
print("3.SIN")
a=(input("CHOSE A OPTION: "))


try:
    if a=="1":
        b=float(input("ENTER A NUMBER: "))
        print("THE ANSWER IS",tan())

    elif a=="2":
        c=float(input("ENTER A NUMBER: "))
        print("THE ANSWER IS",cos())

    elif a=="3":
        d=float(input("ENTER A NUMBER: "))
        print("THE ANSWER IS",sin())

    else:
        raise ValueError

except ValueError:
    print("INVALID INPUT")
        


