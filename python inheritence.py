"""#Question 1
class person:
    def __init__(self):
        self.pname="Aditya"
        self.page=18
    def display(self):
        print("Person name is:",self.pname)
        print("Person age is:",self.page)

class student(person):
    def __init__(self):
        person.__init__(self)
        self.sname="Vijay"
        self.sage=18
    def work(self):
        print(f"student name is:{self.sname}")
        print(f"student age is:{self.sage}")

stud=student()
stud.display()
stud.work()
print("==========****==========")
#Question 2
class vehicle:
    def __init__(self):
        self.vname="car"
        
    def display(self):
        print(f"Vehicle name is:{self.vname}")
    
class car(vehicle):
    def __init__(self):
        vehicle.__init__(self)
        self.cname="BMW"
        self.color="Blue"
    def show(self):
        print(f"Car name is:{self.cname}")
        print(f"Car color is:{self.color}")

c=car()
c.display()
c.show()
print("==========****==========")

#Question 3
class employee:
    def __init__(self):
        self.empid=123
        self.ename="pratik"        
    def display(self):
        print(f"Employee id is:{self.empid}")
        print(f"Employee name is:{self.ename} ")
class manager(employee):
    def __init__(self):
        employee.__init__(self)
        self.name="Vijay"
        self.sal=50000
    def show(self):
        print(f"Manager name is:{self.name}")
        print(f"Manager salary is:{self.sal}")

m=manager()
m.display()
m.show()
print("==========****==========")

#Question 4
class animal:
    def __init__(self):
        self.name="Dog"
                
    def display(self):
        print(f"Animal name is:{self.name}")
class dog(animal):
    def __init__(self):
        animal.__init__(self)
        self.sound="Barks"
    def show(self):
        print(f"Dog sound is:{self.sound}")

d=dog()
d.display()
d.show()
print("==========****==========")

#Question 5
class BankAccount:
    def __init__(self):
        self.acc_holder="Aditya"
    def display(self):
        print(f"Account Holder name is:{self.acc_holder}")
class SavingAccount(BankAccount):
    def __init__(self):
        BankAccount.__init__(self)
        self.acc_no=123
        self.balance=25000
    def show(self):
        print(f"Account number is:{self.acc_no}")
        print(f"Account balance is:{self.balance}")

sa=SavingAccount()
sa.display()
sa.show()
print("==========****==========")

#Question 6
class student:
    def __init__(self):
        self.__name="Aditya"
        self.__marks=86
    def display(self):
        print(f"student name and marks is:{self.__name} {self.__marks}")

obj=student()
obj.display()
print(obj.__name)
print(obj.__marks)
"""

class  employee:
    def __init__(self):
        self._ename="vijay"
        self.__salary=20000
    def display(self):
        print("information of employee is:")

emp=employee()
emp.display()
print(emp._ename)
print(emp.__salary)






