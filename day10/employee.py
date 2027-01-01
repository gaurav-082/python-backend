def calculate_annual_salary(monthly_salary):
    return monthly_salary * 12

def calculate_bonus(monthly_salary, bonus_percentage):

    return monthly_salary * 12 * bonus_percentage / 100

def calculate_total_salary(monthly_salary, bonus_percentage):

    return calculate_annual_salary(monthly_salary) + calculate_bonus(monthly_salary, bonus_percentage)

def calculate_monthly_bonus(monthly_salary, bonus_percentage):

    return monthly_salary * bonus_percentage / 100

