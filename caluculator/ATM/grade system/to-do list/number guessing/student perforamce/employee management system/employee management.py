employees = []
def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    age = input("Enter Age: ")
    department = input("Enter Department: ")
    salary = input("Enter Salary: ")
    employee = {
        "ID": emp_id,
        "Name": name,
        "Age": age,
        "Department": department,
        "Salary": salary
    }
    employees.append(employee)
    print("\nEmployee Added Successfully!\n")
def view_employees():
    if len(employees) == 0:
        print("\nNo Employee Records Found.\n")
    else:
        print("\nEmployee Records")
        print("-" * 60)
        for emp in employees:
            print(f"ID         : {emp['ID']}")
            print(f"Name       : {emp['Name']}")
            print(f"Age        : {emp['Age']}")
            print(f"Department : {emp['Department']}")
            print(f"Salary     : {emp['Salary']}")
            print("-" * 60)
def search_employee():
    emp_id = input("Enter Employee ID to Search: ")
    for emp in employees:
        if emp["ID"] == emp_id:
            print("\nEmployee Found")
            print(emp)
            return
    print("\nEmployee Not Found!\n")
def update_employee():
    emp_id = input("Enter Employee ID to Update: ")
    for emp in employees:
        if emp["ID"] == emp_id:
            emp["Name"] = input("Enter New Name: ")
            emp["Age"] = input("Enter New Age: ")
            emp["Department"] = input("Enter New Department: ")
            emp["Salary"] = input("Enter New Salary: ")
            print("\nEmployee Updated Successfully!\n")
            return
    print("\nEmployee Not Found!\n")
def delete_employee():
    emp_id = input("Enter Employee ID to Delete: ")

    for emp in employees:
        if emp["ID"] == emp_id:
            employees.remove(emp)
            print("\nEmployee Deleted Successfully!\n")
            return
    print("\nEmployee Not Found!\n")
while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice! Please Try Again.")