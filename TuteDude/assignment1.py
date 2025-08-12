import pandas as pd



def add_employee(employee_dict):
    while True:
        emp_id = input("Employee ID: ")
        if emp_id in employee_dict:
            print("Please enter a unique value.")
        else:
            break 
    name = input("Employee Name: ")
    age = input("Employee Age: ")
    salary = input("Employee Salary: ")
    employee_dict[emp_id] = {
        "name": name,
        "age": age,
        "salary": salary
    }
    print("Employee was successfully added!")


def view_employees(employee_dict):
    if employee_dict:
        df = pd.DataFrame.from_dict(employee_dict, orient='index')
        df.index.name = 'Employee ID'
        print("\nEmployee Records:\n")
        print(df.to_string())
    else:
        print("No employee records to display.")

def search_employees(employee_dict):
    employeeid = input("Enter Employee ID: ")
    if employeeid in employee_dict:
        for key, value in employee_dict[employeeid].items():
            print(f"{key}: {value}")
    else:
        print("Employee not found")



def main():
    employee_dict = {}

    def show_menu():
        print("\n--- Main Menu ---")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print("You selected Option 1.")
            add_employee(employee_dict)

        elif choice == "2":
            print("You selected Option 2.")
            view_employees(employee_dict)

        elif choice == "3":
            print("You selected Option 3.")
            search_employees(employee_dict)

        elif choice == "4":
            print("Exiting the program. Thank you!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()