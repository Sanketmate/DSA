a = int(input("Enter your 1st No: "))
b = int(input("Enter your 2nd No: "))
c = int(input("Enter your 3rd No: "))

if a > b:
    if a > c:
        print(a, "is Greatest")
    elif a == c:
        print(a, "and", c, "are equal and greatest")
    else:
        print(c, "is Greatest")
else:
    if b > c:
        print(b, "is Greatest")
    elif b == c:
        print(b, "and", c, "are equal and greatest")
    else:
        print(c, "is Greatest")