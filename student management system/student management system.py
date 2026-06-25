students = {}

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = input("Enter Marks: ")

    students[roll_no] = {
        "Name": name,
        "Marks": marks
    }
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No student records found.\n")
        return

    print("\nStudent Records:")
    for roll_no, details in students.items():
        print(f"Roll No: {roll_no}")
        print(f"Name: {details['Name']}")
        print(f"Marks: {details['Marks']}")
        print("-" * 20)

def search_student():
    roll_no = input("Enter Roll Number to search: ")

    if roll_no in students:
        print("\nStudent Found:")
        print(f"Name: {students[roll_no]['Name']}")
        print(f"Marks: {students[roll_no]['Marks']}\n")
    else:
        print("Student not found.\n")

def delete_student():
    roll_no = input("Enter Roll Number to delete: ")

    if roll_no in students:
        del students[roll_no]
        print("Student deleted successfully!\n")
    else:
        print("Student not found.\n")

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you for using Student Management System!")
        break
    else:
        print("Invalid choice! Please try again.")