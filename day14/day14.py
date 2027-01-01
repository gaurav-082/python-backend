# Exercise 1 -- DataFrame basics

import pandas as pd

data = {
    "employee_id": [101, 102, 103, 104, 105, 106],
    "name": ["Gaurav", "Rahul", "Amit", "Priya", "Neha", "Karan"],
    "age": [24, 27, 30, 32, 29, 35],
    "department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "salary": [30000, 35000, 45000, 52000, 40000, 65000],
    "experience": [1, 2, 5, 7, 4, 10]
}

df = pd.DataFrame(data)

print(df)
print(df.head(3))
print(df.tail(2))
print(df.info())
print(df.dtypes)
print(df.describe())

# Exercise 2 -- Series and column selection 

print(df['name'])
print(df['salary'])
print(df[['name','department']])
print(df[['employee_id','name','salary']])
print(f"Average Salary: ₹{df['salary'].mean():.2f}")

# Exercise 3 -- Row Selection

print(df.loc[0])
print(df.iloc[0:3])
print(df.loc[1:4])
print(df.iloc[2:5])
print(df.loc[0:2, ['name','salary']])

# Exercise 4 -- Filtering

print(df[df['salary'] > 40000])
print(df[df['age'] < 30])
print(df[df['department'] == 'IT'])
print(df[(df['age'] >= 30) & (df['salary'] >= 45000)])
print(df[(df['department'] == 'HR') | (df['salary'] >= 50000)])

# Exercise 5 -- Adding and updating columns

df['annual_salary'] = df['salary'] * 12
df['salary_status'] = df['salary'].apply(lambda salary: "High Salary" if salary >= 45000 else "Normal Salary")
df['salary'] = df['salary'] + df['salary'] * 0.1
print(df)
df = df.drop(columns= "annual_salary")
print(df)

# Exercise 6 -- Sorting and Statistics

print(df.sort_values(by = "salary", ascending= True))
print(df.sort_values(by = "salary", ascending= False))
print(f"Total Salary: ₹{df['salary'].sum()}")
print(f"Average Salary: ₹{df['salary'].mean():.2f}")
print(f"Highest Salary: ₹{df['salary'].max()}")
print(f"Lowest Salary: ₹{df['salary'].min()}")
print(df['department'].value_counts())

# Exercise 7 -- GroupBy

dep_salary_avg = df.groupby('department')['salary'].mean()
dep_salary_total = df.groupby('department')['salary'].sum()
dep_salary_max = df.groupby('department')['salary'].max()
dep_employee_count = df.groupby('department')['employee_id'].count()
dep_agg = df.groupby('department')['salary'].agg(['mean','sum','max','min','count'])

# Exercise 8 -- Missing values

data = {
    "name": ["Gaurav", "Rahul", "Amit", "Priya", "Neha"],
    "salary": [30000, None, 45000, None, 40000],
    "department": ["IT", "HR", None, "Finance", "HR"]
}
df = pd.DataFrame(data)
print(df)
print(df.isna())
print(df.isna().sum())
df['salary'] = df['salary'].fillna(df['salary'].mean())
df['department'] = df['department'].fillna('Unknown')
print(df)

# Exercise 9 -- CSV handling

df = pd.read_csv('day14/employees.csv')
print(df.head(3))
print(df['salary'].mean())
df = df[df['salary'] > 40000]
df.to_csv("day14/high_salary_employees.csv", index = False)
