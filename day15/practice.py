import matplotlib.pyplot as plt

department = ['IT', 'HR', 'Store','PNM','Compliance']
employees = [18,10,20, 32, 12]
plt.bar(department, employees)
plt.title("Department-wise Employee Count")
plt.xlabel('Department')
plt.ylabel("Number of Employees")
plt.show()

departments = ["IT", "HR", "Finance"]
average_salary = [46667, 37500, 52000]
plt.bar(departments, average_salary)
plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary (₹)")
plt.show()

plt.barh(departments, average_salary)
plt.title("Department-wise Average Salary")
plt.xlabel("Average Salary (₹)")
plt.ylabel("Department")
plt.show()

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [10000, 15000, 12000, 20000, 25000, 30000]
plt.plot(months, sales, marker = "o")
plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.show()

experience = [1, 2, 5, 7, 4, 10]
salary = [30000, 35000, 45000, 52000, 40000, 65000]
plt.scatter(experience, salary)
plt.title("Employee Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary (₹)")
plt.show()

ages = [24, 27, 30, 32, 29, 35, 26, 41, 31, 28]
plt.hist(ages, bins= 5)
plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Employees")
plt.show()

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [10000, 15000, 12000, 20000]
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales Report")
plt.xlabel("Month")
plt.ylabel("Sales (₹)")
plt.grid(True)
plt.legend()
plt.show()

departments = ["IT", "HR", "Finance"]
employees = [3, 2, 1]
salary = [46667, 37500, 52000]
plt.subplot(1, 2, 1)
plt.bar(departments, employees)
plt.title("Employee Count")
plt.subplot(1, 2, 2)
plt.bar(departments, salary)
plt.title("Average Salary")
plt.tight_layout()
plt.show()

departments = ["IT", "HR", "Finance"]
employees = [3, 2, 1]
plt.bar(departments, employees)
plt.title("Department-wise Employee Count")
plt.savefig("day15/employee_chart.png")
plt.show()