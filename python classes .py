#Question 1
class student:
    def __init__(self):
        self.name='aditya'
        self.age=18
    def show(self):
        print(f"name is {self.name}")
        print(f"age is {self.age}")
stud=student()
stud.show()

#Question 2
class employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id=emp_id
        self.name=name
        self.salary=salary
    def show_details(self):
        print(f"employee id is {self.emp_id}")       
        print(f"employee name is {self.name}")
        print(f"employee salary is {self.salary}")

emp=employee(245,"Vijay",65000)
emp.show_details()

#Question 3
class car:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def display_car(self):
        print(f"car brand  is {self.brand}")       
        print(f"car model is {self.model}")
        print(f"car price is {self.price}")

c=car("BMW","M5",50000000)
c.display_car()

#Question 4
class book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
    def book_info(self):
        print(f"book title is: {self.title}")       
        print(f"book author is: {self.author}")
        print(f"book price is: {self.price}")

b=book("Roshni","vijay",2000)
b.book_info()

#Question 5
class rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def calculate_area(self):
        area=self.length*self.width
        print(f"Area of rectangele is:{area}")

rect=rectangle(6,6)
rect.calculate_area()

#Question 6
class circle:
    def __init__(self,rad):
        self.rad=rad
    def calculate_area(self):
        area= 3.14 * self.rad * self.rad
        print(f"Area of circle is:{area}")

c=circle(20)
c.calculate_area()

#Question 7
class Bank_acc:
    def __init__(self,ac_no,name,bal):
        self.ac_no=ac_no
        self.name=name
        self.bal=bal
        print(f"Account number is :{ac_no}")
        print(f"Account holder name is :{name}")
        print(f"Before deposit balance is :{bal}")
    def deposit(self):
        self.bal+=2000
        print(f"After deposit balance is:{self.bal}")
        print("deposited successfully!")
    def withdraw(self):
        self.bal-=1000
        print(f"After withdrawal balance is:{self.bal}")
        print("Withdrawal successfully!")
    def check_bal(self):
        print(f"Total balance is:{self.bal}")

bnk=Bank_acc(2659,"Aditya",10000)
bnk.deposit()
bnk.withdraw()
bnk.check_bal()
print("-----------*********------------")
#Question 8
class product:
    def __init__(self,id,name,quantity,price):
        self.id=id
        self.name=name
        self.quantity=quantity
        self.price=price
        print(f"Product id is :{id}")
        print(f"Product name is :{name}")
        print(f"Product quantity is :{quantity}")
        print(f"Product price is :{price}")
    def add_stock(self):
        self.quantity+=25
        print(f"After adding product quantity is :{self.quantity}")
    def remove_stock(self):
        self.quantity-=15
        print(f"After selling product quantity is :{self.quantity}")
    def display_product(self):
        print(f"Total product quantity left is :{self.quantity}")

pr=product(123,"Rice",35,1200)
pr.add_stock()
pr.remove_stock()
pr.display_product()
print("-----------*********------------")

#Question 9
class mobile:
    def __init__(self,brand,model,RAM,price):
        self.brand=brand
        self.model=model
        self.RAM=RAM
        self.price=price
    def display_specs(self):
        print(f"brand is:{self.brand}")
        print(f"model is:{self.model}")
        print(f"RAM is:{self.RAM}")
        print(f"price is:{self.price}")

mob=mobile("Oneplus","Nord CE 5","8GB",25000)
mob.display_specs()
print("----------*********------------")

















