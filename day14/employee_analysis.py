import pandas as pd

df = pd.read_csv("day14/employees.csv")

print("Employee Records: ")
print(f"Total Employees: {df['employee_id'].count()}")
print(df.info())

average_age = df['age'].mean()
average_experience = df['experience'].mean()
total_salary = df['salary'].sum()
average_salary = df['salary'].mean()
highest_salary = df['salary'].max()
lowest_salary = df['salary'].min()

print(df[df['department'] == 'IT'])
print(df[df['salary'] > 40000])
print(df[df['experience'] >= 5])
print(df[(df['age'] >= 30) & (df['salary'] >= 45000)])

print(df.groupby('department')['employee_id'].value_counts())
print(df.groupby('department')['salary'].sum())
print(df.groupby('department')['salary'].mean())
print(df.groupby('department')['salary'].max())
print(df.groupby('department')['salary'].min())

print(df.sort_values(by="salary", ascending= False))
print(df[df['salary'] == df['salary'].max()])
print(df[df['salary'] == df['salary'].min()])

df['annual_salary'] = df['salary'] * 12
df['salary_status'] = df['salary'].apply(lambda salary: "High salary" if salary >= 45000 else "Normal Salary")

df.to_csv('day14/employee_report.csv', index= False)

high_salary_df = df[df['salary'] > 40000]

high_salary_df.to_csv('day14/high_salary_employees.csv', index = False)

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
