import matplotlib.pyplot as plt

# Exercise 1 -- Basic bar chart 

departments = ["IT", "HR", "Finance", "Sales"]
employees = [15, 10, 8, 12]
plt.bar(departments, employees)
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.show()


# Exercise 2 –- Horizontal bar chart

products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
sales = [50, 120, 80, 40]
plt.barh(products, sales)
plt.title("Product-wise Sales")
plt.xlabel("Number of sales")
plt.ylabel("Products")
plt.show()

# Exercise 3 –- Line chart

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [10000, 15000, 12000, 20000, 25000, 30000]
plt.plot(months, revenue, marker = "o")
plt.title("Months-wise Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue(₹)")
plt.grid(True)
plt.show()

# Exercise 4 -- Pie Chart

departments = ["IT", "HR", "Finance"]
employees = [30, 20, 10]
plt.pie(employees, labels = departments, autopct = "%1.1f%%")
plt.title("Department wise Employee distribution")
plt.show()

# Exercise 5 -- Scatter plot

experience = [1, 2, 3, 5, 7, 10]
salary = [25000, 30000, 35000, 45000, 52000, 70000]
plt.scatter(experience, salary)
plt.title("Experience wise Salary Relationship")
plt.xlabel("Experience")
plt.ylabel("Salary(₹)")
plt.show()

# Exercise 6 -- Histogram

ages = [22, 24, 25, 26, 27, 28, 29, 30,
        31, 32, 33, 35, 36, 38, 40, 42]
plt.hist(ages, bins= 5)
plt.title("Ages wise Employee")
plt.xlabel("Ages")
plt.ylabel("Number of Employees")
plt.show()

# Exercise 7 -- Multiple charts

departments = ["IT", "HR", "Finance"]
employees = [3, 2, 1]
salary = [46667, 37500, 52000]
plt.subplot(1,2,1)
plt.bar(departments, employees)
plt.title("department-wise employee count")
plt.xlabel("Department")
plt.ylabel("Number of Employee")
plt.subplot(1,2,2)
plt.bar(departments, salary)
plt.title("department-wise average salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.show()

# Exercise 8 -- Save chart

products = ["Laptop", "Mouse", "Keyboard"]
sales = [50, 120, 80]
plt.bar(products, sales)
plt.title("Product-wise Sales chart")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.savefig("day15/product_sales_chart.png")
plt.show()