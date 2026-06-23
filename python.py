print("welcome to sumago")
print("python program")
#simple program
a=20
if a<25:
    print("the value of a is ",a)

name="Aditya"
print("name is",name)
print("datatype of name is",type(name)) 

x,y,z=10,20,30
print("the numbers ",x,y,z)

x=y=z=600
print("the num",x,y,z)
 
name=input("enter your name:")
print("name is",name)

age=int(input("enter age "))
print("age is",age)

a=10
b=20
print("addition is",a+b)

#comparsssion operator

print(a==b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

#Bitwise operator
a=5
b=3
print(a & b)
print(a | b)
print(a ^ b)
print(a << b)
print(a >> b)

#Assignment Operator
a=10
b=10
a+=b
print(a)
a-=b
print(a)
a*=b
print(a)

#identity operator
a=12
b=12
print(a is b)
print(a is not b)

#membership operator
list1=[1,2,3,4,5]
print(2 in list1,list1)
print(6 not in list1,list1)

#logical operator
x=True
y=False
print(x and y)
print(x or y)
print(not x)
