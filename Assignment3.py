#Question 1
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a>=b and a>=c:
    print("Greatest number is: ",a)
elif b>=a and b>=c:
    print("Greatest number is: ",b)
else:
    print("Greatest number is: ",c)

#Question 2
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

#Question 3
ch = input("Enter a chracter: ")

if ch.isupper():
    print("Uppercase latter")
elif ch.islower():
    print("Lowercase latter")
else:
    print("Not an alphabet")

#Question 4
x = input("Enter something: ")

if x.isdigit():
    print("It is a number.")
else:
    print("It is a character.")