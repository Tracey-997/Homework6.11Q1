def roots(a,b,c):


    if b**2 - 4*a*c == 0:
        print("There is only one root")
        print(-b/(2*a))
    elif b**2 - 4*a*c > 0:
        print("There is only two root")
    else:
        print("There is no root")

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))


roots(a,b,c)