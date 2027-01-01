# for exercise 10
def calculate_annual_salary(monthly_salary):
    return monthly_salary * 12

def calculate_annual_bonus(monthly_salary, bonus_percentage):

    return monthly_salary * 12 * bonus_percentage / 100

def calculate_total_annual_salary(monthly_salary, bonus_percentage):

    return calculate_annual_salary(monthly_salary) + calculate_annual_bonus(monthly_salary, bonus_percentage)


# for project 


def calculate_annual_salary(monthly_salary):

    return monthly_salary * 12


def calculate_annual_bonus(monthly_salary, bonus_percentage):

    annual_salary = calculate_annual_salary(monthly_salary)

    return annual_salary * bonus_percentage / 100


def calculate_total_annual_salary(monthly_salary, bonus_percentage):

    annual_salary = calculate_annual_salary(monthly_salary)

    annual_bonus = calculate_annual_bonus(
        monthly_salary,
        bonus_percentage
    )

    return annual_salary + annual_bonus

