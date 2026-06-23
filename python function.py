"""#Question 1
sqr=lambda x:x*x
print(sqr(5))

#Question 2
cube=lambda y:y*y*y
print(cube(4))

#Question 3
sum=lambda x,y:x+y
print(sum(6,6))

#Question 4
product=lambda x,y:x*y
print(product(6,7))

#Question 5
def factorial(n):
    fact=1
    for i in range(1,n+1):
     fact *=i
    return fact
print(factorial(5))

#Question 6
str=lambda name:name[::1]
print(str("aditya"))

#Question 7
count_vowel = lambda s: sum(1 for char in s.lower() if char in 'aeiou')
print(count_vowel("vijay"))

#Qustion 8
def largest_element(lst):
    return max(lst)
number=[10,24,7,79,46]
print(largest_element(number))

#Question 9
def smallest_element(lst):
    return min(lst)
number=[10,24,7,79,46]
print(smallest_element(number))

#Question 10
def average_of_five(a,b,c,d,e):
    return a+b+c+d+e /5
print(average_of_five(10,10,10,10,10))

#Question 11
def hello_world():
    print("Hello,World!")
hello_world() 

#Question 12
def display_name():
    print("name is aditya")
display_name()

#Question 13
def print_number():
    for i in range(1,11):
        print(i)
print_number()

#Question 14
def print_even_number():
       for i in range(1,21):
         print(i)
print_even_number()

#Question 15
def print_odd_number():
       for i in range(1,21):
         print(i)
print_odd_number()

#Question 16
def multiplication_table_5():
    for i in range(1,11):
        print(f"5*{i}={5*i}")
multiplication_table_5()

#Question 17
def find_sqr(n):
    return n*n
print(find_sqr(5))

#Question 18
def find_cube(n):
    return n*n*n
print(find_cube(5))

#Question 19
def add_number(a,b):
    return a+b
print(add_number(10,20))

#Question 20
def difference_number(a,b):
    return a-b
print(difference_number(10,20))

#Question 21
def product_number(a,b):
    return a*b
print(product_number(10,20))

#Question 22
def division_number(a,b):
    return a/b
print(division_number(10,20))

#Question 23
def max_of_two(a,b):
    if a>b:
        return a
    else:
        return b
print(max_of_two(10,20))

#Question 24
def min_of_two(a,b):
    if a<b:
        return a
    else:
        return b
print(min_of_two(10,20))

#Question 25
def check_even_odd(num):
    if num%2==0:
        return "even"
    else:
        return "odd"
print(check_even_odd(7))
print(check_even_odd(10))

#Question 26
def check_positive_negative(num):
    if num%2==0:
        return "positive"
    else:
        return "negative"
print(check_positive_negative(7))
print(check_positive_negative(10))

#Question 27
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
num=5
print("factorial of",num is factorial(num))

#Question 28
def divisible_by_5(num):
    return num%5==0
num=25
if divisible_by_5(num):
    print("divisible by 5")
else:
    print("is not divisible by 5")

    #Question 29
    def count_char(s):
        return len(s)
    text=("hello aditya")
    print("number of char:",count_char(text))"""

def checkEo():
    num=int(input("Enter a number"))
    if num%2==0:
        print("even")
    else:
        print("odd")
    return num

a=checkEo()
print(a)
    
def lines():
    num=int(input("Enter the number of lines "))
    for i in range(1,num+1):
        for j in range(i):
            print("@",end=" ")
        print()

    return num

triangle=lines()
print(triangle)

    
