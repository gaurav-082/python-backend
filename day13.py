import numpy as np

employee_ids = np.array([
    101, 102, 103, 104, 105,
    106, 107, 108, 109, 110
])

ages = np.array([
    24, 27, 30, 32, 29,
    35, 26, 41, 31, 28
])

salaries = np.array([
    30000, 35000, 45000, 52000, 40000,
    65000, 32000, 120000, 48000, 38000
])

experience = np.array([
    1, 2, 5, 7, 4, 10, 2, 15, 6, 3
])

# Exercise 1 --> Basic Employee Statistics

avg_age = np.mean(ages)
print(f"Average Age: {avg_age:.1f}")

avg_experience = np.mean(experience)
print(f"Average Experience: {avg_experience:.1f}")

highest_salary = np.max(salaries)
print(f"Highest Salary: {highest_salary}")

lowest_salary = np.min(salaries)
print(f"Lowest Salary: {lowest_salary}")

total_salary = np.sum(salaries)
print(f"Total Salary: {total_salary}")

# Exercise 2 --> Employee Filtering

employee1 = employee_ids[(ages >= 30)]
print(employee1)

employee2 = employee_ids[(salaries > 40000)]
print(employee2)

employee3 = employee_ids[(ages >= 30)& (salaries >= 45000)]
print(employee3)

employee4 = employee_ids[(ages < 30) | (experience >= 10)]
print(employee4)


# Exercise 3 --> Highest Paid Employee

highest_salary = np.max(salaries)
print(f"Highest Salary: {highest_salary}")

highest_salary_index = np.argmax(salaries)
print(f"Index of highest salary: {highest_salary_index}")
print(f"Employee ID of highest-paid employee: {employee_ids[highest_salary_index]}")

lowest_salary = np.min(salaries)
print(f"Lowest Salary: {lowest_salary}")

lowest_salary_index = np.argmin(salaries)
print(f"Employee ID of lowest-paid employee: {employee_ids[lowest_salary_index]}")

# Exercise 4 --> Average Salary of Experienced Employees

average_salary = np.mean(salaries[(ages >= 30)])
print(f"Average Salary: ₹{average_salary:.0f}")

# Exercise 5 --> Remove Outliers and Calculate Average

q1 = np.percentile(salaries, 25)
q3 = np.percentile(salaries, 75)

iqr = q3 - q1

lower_limit = q1 - (1.5 * iqr)

upper_limit = q3 + (1.5 * iqr)

outlier_salary = salaries[(salaries < lower_limit) | (salaries > upper_limit)]

salary_without_outlier = salaries[(salaries >= lower_limit) & (salaries <= upper_limit)]

print(f"Q1: {q1:.0f}")
print(f"Q3: {q3:.0f}")
print(f"IQR: {iqr:.0f}")
print(f"Lower Limit: {lower_limit:.0f}")
print(f"Upper Limit: {upper_limit:.0f}")
print(f"Outlier: {outlier_salary}")
print(f"Average Salary without Outlier: {np.mean(salary_without_outlier):.2f}")
      
# Exercise 6 --> Complete Employee Analysis Program

employee_count = len(employee_ids)
print(f"Employee count: {employee_count}")

average_age = np.mean(ages)
print(f"Average age: {average_age}")

average_experiece = np.mean(experience)
print(f"Average Experience: {average_experiece}")

total_salary = np.sum(salaries)
print(f"Total Salary expenditure: ₹{total_salary}")

highest_paid_id = employee_ids[(np.argmax(salaries))]
print(f"Highest-paid employee ID: {highest_paid_id}")

employee1 = employee_ids[(salaries > 40000)]
print(f"Employees earning above ₹40,000: {employee1}")

avg_salary1 = np.mean(salaries[(ages >= 30)])
print(f"Average salary of employees agedc 30 or above: ₹{avg_salary1}")

q1 = np.percentile(salaries, 25)
q3 = np.percentile(salaries, 75)

iqr = q3 - q1

lower_limit = q1 - (1.5 * iqr)

upper_limit = q3 + (1.5 * iqr)

outlier_salary = salaries[(salaries < lower_limit) | (salaries > upper_limit)]
print(f"Outlier salary detection: {outlier_salary}")

salary_without_outlier = salaries[(salaries >= lower_limit) & (salaries <= upper_limit)]
print(f"Average salary without outliers: ₹{np.mean(salary_without_outlier):.2f}")


normalized_salary = (salaries - np.min(salaries)) / (np.max(salaries) - np.min(salaries))

print(f"Min-Max normalized salary array: {normalized_salary}")

# Mini Project -- Employee Data Analysis

import numpy as np

employee_ids = np.array([101, 102, 103, 104, 105,
                         106, 107, 108, 109, 110])

ages = np.array([24, 27, 30, 32, 29,
                 35, 26, 41, 31, 28])

salaries = np.array([30000, 35000, 45000, 52000, 40000,
                     65000, 32000, 120000, 48000, 38000])

experience = np.array([1, 2, 5, 7, 4, 10, 2, 15, 6, 3])

employee_count = len(employee_ids)
print(f"Total number of employees: {employee_count}")

average_age = np.mean(ages)
print(f"Average age: {average_age}")

average_experience = np.mean(experience)
print(f"Average experience: {average_experience}")

total_salary = np.sum(salaries)
print(f"Total salary: ₹{total_salary}")

average_salary = np.mean(salaries)

highest_salary = np.max(salaries)
print(f"Highest salary: {highest_salary}")

lowest_salary = np.min(salaries)
print(f"Lowest salary: {lowest_salary}")

employee1 = employee_ids[ages >= 30]
employee2 = employee_ids[salaries > 40000]
employee3 = employee_ids[(ages >= 30) & (salaries > 45000)]
employee4 = employee_ids[(ages < 30) | (experience >= 10)]

print(f"Employees aged 30 or above: {employee1}")
print(f"Employees earning more than ₹40,000: {employee2}")
print(f"Employees aged 30 or above AND earning at least ₹45,000: {employee3}")
print(f"Employees aged below 30 OR having at least 10 years of experience: {employee4}")

highest_paid_index = np.argmax(salaries)
lowest_paid_index = np.argmin(salaries)

print(f"Highest salary: ₹{highest_salary} and employee ID: {employee_ids[highest_paid_index]}")
print(f"Lowest salary: ₹{lowest_salary} and employee ID: {employee_ids[lowest_paid_index]}")


q1 = np.percentile(salaries, 25)
q3 = np.percentile(salaries, 75)

iqr = q3 - q1

lower_limit = q1 - (1.5 * iqr)

upper_limit = q3 + (1.5 * iqr)

outlier_salary = salaries[(salaries < lower_limit) | (salaries > upper_limit)]
print(f"Outlier salary detection: {outlier_salary}")

salary_without_outlier = salaries[(salaries >= lower_limit) & (salaries <= upper_limit)]
print(f"Average salary without outliers: ₹{np.mean(salary_without_outlier):.2f}")

normalized_salary = (salaries - np.min(salaries)) / (np.max(salaries) - np.min(salaries))

print(f"Min-Max normalized salary array: {normalized_salary}")

employee_full_data = np.column_stack([employee_ids, ages, salaries, experience])


print("\n========== EMPLOYEE DATA ANALYSIS ==========\n")

print(f"Total Employees: {employee_count}")
print(f"Average Age: {average_age}")
print(f"Average Experience: {average_experience}")
print(f"Total Salary: {total_salary}")
print(f"Average Salary: {average_salary}")

print()
print(f"Highest Paid Employee: {employee_ids[highest_paid_index]}")
print(f"Lowest Paid Employee: {employee_ids[lowest_paid_index]}")

print()
print(f"Employee earning above ₹40,000: {employee2}")
print(f"Employees aged 30 or above: {employee1}")

print()
print(f"Salary Ouliers: {outlier_salary}")
print(f"Average Salary Excluding Outliers: {np.mean(salary_without_outlier):.2f}")

print()
print("========== ANALYSIS COMPLETED ==========")
