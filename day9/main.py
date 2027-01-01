# Exercise 1

file = open("day9/student.txt", "w")

file.write("Gaurav Kumar")
file.write("\nB.Tech Computer Science and Engineering")
file.write("\nIndian Institute of Technology, Mandi")

file.close()

file = open("day9/student.txt", "r")

content = file.read()
print(content)
file.close()

# Exercise 2

with open("day9/sample.txt","w") as file:
    file.write("Python\nJava\nSQL\nFastAPI\nDjango")

with open("day9/sample.txt","r") as file:
    content = file.read()
    print(content)

with open("day9/sample.txt","r") as file:
    print(file.readline())
    print(file.readline())
    print(file.readline())
    print(file.readline())

with open("day9/sample.txt","r") as file:
    content = file.readlines()
    print(content)

# Exercise 3

with open("day9/student.txt","a") as file:
    file.write("\nPython Backend Developer")

with open("day9/student.txt","r") as file:
    content = file.read()
    print(content)  

# Exercise 4

with open("day9/sample2.txt","w") as file:

    file.write("Python is a programming language.")
    file.write("\nPython is easy to learn.")
    file.write("\nI am learning Python Backend Development.")
    file.write("\nFile handling is an important concept.")

def lines_and_words_and_chars_count(file_name):

    with open(f"day9/{file_name}","r") as file:
            content = file.readlines()
            count = 0
            char_count = 0
            for line in content:
                l = line.split()
                count += len(l)

                for word in l:
                     char_count += len(word)
            print(f"Total lines count in {file_name} file: {len(content)}")        
            print(f"Total words count in {file_name} file: {count}")
            print(f"Total characters count in {file_name} file: {char_count}")

lines_and_words_and_chars_count("sample2.txt")

# Exercise 5

def file_exist(file_name):

    try:
        with open(f"day9/{file_name}","r") as file:
            content = file.read()

            if len(content) == 0:
                print("File is empty")
            else:
                print("File exist!")
    except FileNotFoundError:
        print(f"File name {file_name} does not exist.")

file_name = input("Enter the file name: ")

file_exist(file_name)



# with open("day9/employees.txt", "w") as file:
#     file.write("101,Gaurav,26500")
#     file.write("\n102,Rahul,30000")
#     file.write("\n103,Amit,28000")
#     file.write("\n104,Priya,35000")


# Mini Project - Employee Record Manager

def add_employee():

    with open("day9/employees.txt", "r") as file:
        content = file.readlines()
        employee_id_list = []

        for line in content:
            employee_data = line.strip().split(",")
            employee_id_list.append(employee_data[0])

    employee_id = input("Enter Employee ID: ").strip()
    if len(employee_id) == 0:
        print("Employee Id must not be empty")
        return
    elif employee_id in employee_id_list:
        print("Employee id already exist!")
        return

    employee_name = input("Enter Employee Name: ").strip()
    if len(employee_name) == 0:
        print("Employee name must not be empty")
        return
    elif "," in employee_name:
        print("Employee name must not contain comma")
        return

    employee_salary = input("Enter Monthly Salary: ").strip()

    try:
        if int(employee_salary) <= 0:
            print("Employee Salary must be a positive number")
            return
    except ValueError:
        print("Enter the employee salary in the correct format.")
        return

    with open("day9/employees.txt", "r") as file:
        content = file.read()

    with open("day9/employees.txt", "a") as file:
        if content:
            file.write(f"\n{employee_id},{employee_name},{employee_salary}")
        else:
            file.write(f"{employee_id},{employee_name},{employee_salary}")

        print("Employee added successfully!")

def view_employees():
    with open("day9/employees.txt", "r") as file:
        content = file.readlines()
        

        if len(content) == 0:
            print("No employee records found!")
            return 
        else:
            print(f"{"EMPLOYEE RECORDS".center(36)}")

            print()
            print(f"{"ID".center(10)}   {"Name".center(10)}    {"Salary".center(10)}")
            for line in content:
                employee_data = line.strip().split(",")

                for data in employee_data:
                    print(data.center(10), end = "    ")
                print()

def search_employee():
    employee_id = input("Enter Employee Id: ").strip()
    

    with open("day9/employees.txt", "r") as file:
            content = file.readlines()

            for line in content:
                employee_data = line.strip().split(",")
            

                if employee_data[0] == employee_id:
                    print("\nEmployee Found!")
                    print()
                    print(f"Employee ID: {employee_data[0]}")
                    print(f"Employee Name: {employee_data[1]}")
                    print(f"Employee Salary: {employee_data[2]}")
                    return
                

            print("Employee ID not found!")

def update_employee():
    employee_id = input("Enter Employee ID to update: ").strip()

    with open("day9/employees.txt", "r") as file:
        content = file.readlines()
        data = []
        for line in content:
            employee_data = line.strip().split(",")
            data.append(employee_data)

        for employee_data in data:
            if employee_id == employee_data[0]:
                print("\nCurrent Details:")
                print(f"Name: {employee_data[1]}")
                print(f"Salary: {employee_data[-1]}\n")

                employee_new_name = input("Enter New Name: ").strip()

                if len(employee_new_name) == 0:
                    print("Employee name must not be empty")
                    return
                elif "," in employee_new_name:
                    print("Employee name must not contain comma")
                    return
                else:
                    employee_data[1] = employee_new_name

                employee_new_salary = input("Enter New Salary: ").strip()

                try:
                    if int(employee_new_salary) <= 0:
                        print("Employee Salary must be a positive number")
                        return
                except ValueError:
                    print("Enter the employee salary in the correct format.")
                    return
                employee_data[2] = employee_new_salary

                with open("day9/employees.txt", "w") as file:

                    for new_employee_data in data:
                        file.write(f"{new_employee_data[0]},{new_employee_data[1]},{new_employee_data[2]}\n")

                    print("Employee updated successfully!")
                    return
        print("Employee id not found")
        return

def delete_employee():
    employee_id = input("Enter Employee ID to delete: ").strip()

    with open("day9/employees.txt", "r") as file:
        content = file.readlines()
        data = []
        for line in content:
            employee_data = line.strip().split(",")
            data.append(employee_data)
        new_data = []
        for employee_data in data:
            if employee_id == employee_data[0]:
                continue
            else:
                new_data.append(employee_data)

        if new_data == data:
                print("Employee ID not found!")
        else:
            with open("day9/employees.txt", "w") as file:
            
                for employee_data in new_data:
                    file.write(f"{employee_data[0]},{employee_data[1]},{employee_data[2]}\n")
            
                print("Employee deleted successfully!")
                return
                        
def count_employees():

    with open("day9/employees.txt", "r") as file:
        content = file.readlines()

        print(f"Total Employees: {len(content)}")

def main():

    var = True

    while var:

        print("================================")
        print(f"{"EMPLOYEE RECORD MANAGER".center(32)}")
        print("================================")
        print()
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Count Employees")
        print("7. Exit")
        print()
        try:
            user_choice = int(input("Enter yout choice: "))
        except ValueError:
            print("Enter your choice in the correct format")
            continue


        if user_choice == 1:
            add_employee()

        elif user_choice == 2:
            view_employees()

        elif user_choice == 3:
            search_employee()

        elif user_choice == 4:
            update_employee()

        elif user_choice == 5:
            delete_employee()

        elif user_choice == 6:
            count_employees()

        elif user_choice == 7:
            var = False
        else:
            print("Please select a valid option (1-7).")

if __name__ == "__main__":
    main()





    
