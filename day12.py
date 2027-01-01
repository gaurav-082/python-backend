# Exercise 1 -- Basic Inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course


student1 = Student("Gaurav", 26, "B.tech CSE")

student1.display_person_details()
print(f"Course: {student1.course}")


# Exercise 2 -- Employee Inheritance

class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def display_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")

class Developer(Employee):
    def __init__(self, name, employee_id, programming_language, monthly_salary):
        super().__init__(name, employee_id)
        self.programming_language = programming_language
        self.monthly_salary = monthly_salary

    def calculate_annual_salary(self):
        print(f"Annual Salary: ₹{self.monthly_salary * 12}")

employee1 = Developer("Gaurav Kumar","101","Python", 26500)

employee1.display_details()
print(f"Programming Language: {employee1.programming_language}")
print(f"Monthly Salary: ₹{employee1.monthly_salary}")
employee1.calculate_annual_salary()


# Exercise 3 -- Method Oveririding

class Vehicle:

    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):

    def start(self):
        print("Car engine is starting")

class Bike(Vehicle):

    def start(self):
        print("Bike enginwe is starting")

vehicles = [Vehicle(), Car(), Bike()]

for vehicle in vehicles:
    vehicle.start()


# Exercise 4 -- Encapsulation

class Employee:
    def __init__(self, name, monthly_salary):
        if monthly_salary <= 0:
            raise ValueError ("Monthly salary should be postive")
        else:
            self.name = name
            self.__monthly_salary = monthly_salary

    def get_salary(self):

        print(f"Monthly Salary: ₹{self.__monthly_salary}")

    def set_salary(self, new_salary):
        if new_salary <=0:
            raise ValueError("New Salary must be greater than zero")

        else:
            self.__monthly_salary = new_salary


employee1 = Employee("Gaurav", 26500)
employee1.get_salary()
employee1.set_salary(30000)
employee1.get_salary()
try:
    employee1.set_salary(-5000)
except ValueError as error:
    print(error)

# Exercise 5 -- Polymorphism

class UPIPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI")

class CardPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")

class CashPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash")

pay1 = UPIPayment()
pay2 = CardPayment()
pay3 = CashPayment()

pay1.pay(1000)
pay2.pay(1000)
pay3.pay(1000)

# Exercise 6 -- Debugging Challenge

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_annual_salary(self):
        return self.salary * 12


class Developer(Employee):

    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language


developer = Developer("Gaurav", 26500, "Python")

print(developer.name)
print(developer.calculate_annual_salary())
print(developer.language)

# Mini Project -- Employee Management System using Advanced OOP

class Employee: 
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id
            

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, monthly_salary, bonus):
        super().__init__(name,employee_id)

        if monthly_salary <= 0:
                raise ValueError("Monthly Salary must be positive")
        self.__monthly_salary = monthly_salary

        if bonus <= 0:
            raise ValueError("Bonus percentage must be positive")
        self.bonus = bonus

    def get_salary(self):
            return self.__monthly_salary
    
    def set_salary(self,new_salary):
        if new_salary <= 0:
            raise ValueError("New Monthly Salary must be greater than zero")
        self.__monthly_salary = new_salary
        
    def calculate_annual_salary(self):
        return self.__monthly_salary * 12

    def calculate_bonus(self):
        return self.calculate_annual_salary() * self.bonus / 100

    def calculate_pay(self):
        return self.calculate_annual_salary() + self.calculate_bonus()

class PartTimeEmployee(Employee):

    def __init__(self, name, employee_id, hourly_rate, hours_worked):
        super().__init__(name, employee_id)

        if hourly_rate <= 0:
            raise ValueError("Hourly rate must be positive")

        if hours_worked < 0:
            raise ValueError("Hours worked cannot be negative")

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_monthly_salary(self):
        return self.hourly_rate * self.hours_worked


    
employee1 = FullTimeEmployee("Gaurav Kumar", "101", 26500, 10)

employee2 = PartTimeEmployee("Rahul", "102",300, 80)

employees = [employee1, employee2]

print("========== EMPLOYEE MANAGEMENT SYSTEM ==========")

for employee in employees:
    employee.display_details()
    if isinstance(employee, FullTimeEmployee):
        print("Employee Type: Full Time")
        print(f"Monthly Salary: ₹{employee.get_salary():.2f}")
        print(f"Annual Salary: ₹{employee.calculate_annual_salary():.2f}")
        print(f"Bonus: ₹{employee.calculate_bonus():.2f}")
        print(f"Total Annual Payment: ₹{employee.calculate_pay():.2f}")
        print()
    else:
        print("Employee Type: Part Time")
        print(f"Hourly Rate: ₹{employee.hourly_rate}")
        print(f"Hours Worked: {employee.hours_worked}")
        print(f"Monthly Payment: ₹{employee.calculate_monthly_salary():.2f}")




