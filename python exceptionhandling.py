"""#Question 1
try:
    a=int(input("enter the first number"))
    b=int(input("enter the second number"))
    c=a/b
except ZeroDivisionError:
    print("do not divide by zero")

#Question 2
try:
    num=int(input("Enter the number"))
    print(num)
except ValueError:
    print("the number iis not integer")

#Question 3
try:
    l1=[1,2,3,4,5,6,7,8,9,0]
    print(l1[5])
except IndexError:
    print("entered index is not available")

#Question 5
try:
    dict1={'emp_id':123,'ename':"Yuvraj"}
    print(dict1['sallary'])
except KeyError:
    print("Entered key is not available")

#Question 6
try:
    a=10
    b="sumago"
    c=a+b
except TypeError:
    print("do not add int and string")

#Question 7
try:
    num=int(input("Enter a number"))
    a=num*num
    print(a)
except ValueError:
    print("entered number is not a invalid number")

#Question 9
try:
    tup1=(1,2,3,4,5,6)
    print(tup1[4])
except IndexError:
    print("Entered index is invalid")

#Question 11
try:
    l1=[12,45,11,67,89]
    print(max(l1))
except ValueError:
    print("Entered number is invalid")
"""
#Question 12





