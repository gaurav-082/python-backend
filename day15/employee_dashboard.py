

# Day 15 Mini Project – Employee Analytics Dashboard
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("day14/employees.csv")

counts = df["department"].value_counts()
departments = counts.index.tolist()
employees = counts.values.tolist()

plt.bar(departments, employees)
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.savefig("day15/charts/department_count.png")
plt.show()


dep_avg_salary = df.groupby("department")['salary'].mean()
departments = dep_avg_salary.index.tolist()
avg_salary = dep_avg_salary.to_numpy()

plt.bar(departments, avg_salary)
plt.title("Department-wise average salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("day15/charts/department_salary.png")
plt.show()

employee_salary = df['salary'].values.tolist()

plt.hist(employee_salary, bins= 5)
plt.title("Salary Distribution")
plt.xlabel("Salary(₹)")
plt.ylabel("Number of Employees")
plt.savefig("day15/charts/salary_distribution.png")
plt.show()

experience = df['experience'].values.tolist()
salary = df['salary'].values.tolist()

plt.scatter(experience, salary)
plt.title("Relationship b/w Experience and Salary")
plt.xlabel("Experience")
plt.ylabel("Salary(₹)")
plt.savefig("day15/charts/experience_salary.png")
plt.show()

counts = df["department"].value_counts()
departments = counts.index.tolist()
employees = counts.values.tolist()
dep_avg_salary = df.groupby("department")['salary'].mean()
department = dep_avg_salary.index.tolist()
avg_salary = dep_avg_salary.to_numpy()
experience = df['experience'].values.tolist()
salary = df['salary'].values.tolist()

plt.subplot(2,2,1)
plt.bar(departments, employees)
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.subplot(2,2,2)
plt.bar(department, avg_salary)
plt.title("Department-wise average salary")
plt.xlabel("Department")
plt.ylabel("Average Salary(₹)")

plt.subplot(2,2,3)
plt.hist(salary, bins= 5)
plt.title("Salary Distribution")
plt.xlabel("Salary(₹)")
plt.ylabel("Number of Employees")

plt.subplot(2,2,4)
plt.scatter(experience, salary)
plt.title("Relationship b/w Experience and Salary")
plt.xlabel("Experience")
plt.ylabel("Salary(₹)")

plt.tight_layout()
plt.savefig("day15/charts/employee_dashboard.png")
plt.show()





