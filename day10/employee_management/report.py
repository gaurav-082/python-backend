# for project 
from datetime import datetime

from .salary import (
    calculate_annual_salary,
    calculate_annual_bonus,
    calculate_total_annual_salary
)


def generate_salary_report(employee):

    monthly_salary = employee["monthly_salary"]
    bonus_percentage = employee["bonus_percentage"]

    annual_salary = calculate_annual_salary(monthly_salary)

    annual_bonus = calculate_annual_bonus(
        monthly_salary,
        bonus_percentage
    )

    total_salary = calculate_total_annual_salary(
        monthly_salary,
        bonus_percentage
    )

    current_date = datetime.now().strftime("%d-%m-%Y")

    print("\n========================================")
    print("          EMPLOYEE SALARY REPORT")
    print("========================================")

    print(f"\nReport Date       : {current_date}")

    print(f"Employee ID       : {employee['employee_id']}")
    print(f"Employee Name     : {employee['name']}")

    print(f"\nMonthly Salary    : ₹{monthly_salary:,.2f}")
    print(f"Annual Salary     : ₹{annual_salary:,.2f}")
    print(f"Bonus Percentage  : {bonus_percentage}%")
    print(f"Annual Bonus      : ₹{annual_bonus:,.2f}")

    print("----------------------------------------")

    print(f"Total Annual Salary: ₹{total_salary:,.2f}")

    print("========================================")
