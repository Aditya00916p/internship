#Question 1
a=10
b=20
print("Addition is :",a+b)

#Question 2
length=int(input("enter the length"))
breadth=int(input("enter the breadth"))
print("Area of rectangle is :",length*breadth)

#Question 3
a=5
print("square of a number is:",a*a)
print("cube of a number is:",a*a*a)

#Question 4
num=int(input("enter the number"))
quotient=num//2
remainder=num%2
print("Quotient is :",quotient)
print("Remainder is :",remainder)

#Question 5
minutes=int(input("enter the minutes"))
hours=minutes//60
print("Hours is :",hours)
print("Minutes is :",minutes%60)

#Question6
a=10
b=20
if a==b:
    print("a and b are equal",a,b)
else:
    print("a and b are not equal",a,b)

#Question 7
a=int(input("enter first number"))
b=int(input("enter second number"))
if a>b:
    print("a is greater")
else:
    print("b is greater")   

#Question 8
num1=int(input("enter first number"))
num2=int(input("enter second number"))    
num3=int(input("enter third number"))
if num1>num2 and num1>num3:
    print("num1 is greater")
elif num2>num1 and num2>num3:
    print("num2 is greater")
else:
    print("num3 is greater")

#question 9
marks=int(input("enter the marks"))
if marks>=40:
    print("pass")
else:
    print("fail") 

#Question 10
age=int(input("enter the age"))
if age>=18:
    print("eligible to vote")
else:
    print("not eligible to vote")

#Question 11

a=4
b=5
a+=b
print(a)
a-=b
print(a)
a*=b
print(a)
a/=b
print(a)

#Question 12

bal=5000
bal+=500
print(bal)
bal-=1000
print(bal)

#Question 13

CGPA=float(input("enter the CGPA"))
Back=int(input("enter the backlog"))
if CGPA>=6:
    print("Grade A")
elif CGPA>=5:
    print("Grade B")
else:
    print("Grade C")
if Back<2 and CGPA>6.5:
    print("eligible for placement")
else:
    print("not eligible for placement")
    
    #Question 14

age=int(input("enter the age"))
if age>=20:
    print("eligible to membership")
else:
    print(" not eligible to membership")

#Question 16
char=input("enter the character")
string=input("enter the string")
if char in string:
    print("character is in the string")
else:
    print("character is not in the string")

#Question 17
name=input("enter the names:")
stud_name=input("enter the student name")
if stud_name in name:
    print("student name is in the list")
else:
    print("student name is not in the list")

#Question 18
tuple1=tuple(input("enter the tuple"))
num=int(input("enter the number"))
if num in tuple1:
    print("number is in the tuple")
else:
    print("number is not in the tuple")

#membership operator

num1=list(input("enter the list"))
num2=list(input("enter the list"))
if num1 == num2:
    print("variables are same")
else:
    print("variables are not same")
    print(num1 is num2)

    


