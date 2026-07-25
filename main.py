# Student Management System

students = []

# Add Student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    branch = input("Enter Branch: ")
    marks = float(input("Enter Marks: "))

    student = {
        "ID": stid,
        "Name": name,
        "Age": age,
        "Branch": branch,
        "Marks": marks
    }

    students.append(student)
    print("\nStudent added successfully\n")


# View Students
def view_students():
    if len(students) == 0:
        print("\nNo student records found.\n")
        return

    print("\n Student Records ")
    for student in students:
        print(f"ID     : {student['ID']}")
        print(f"Name   : {student['Name']}")
        print(f"Age    : {student['Age']}")
        print(f"Branch : {student['Branch']}")
        print(f"Marks  : {student['Marks']}")
        print("-" * 30)


# Search Student
def search_student():
    stid = input("Enter Student ID to search: ")

    for student in students:
        if student["ID"] == stid:
            print("\nStudent Found")
            print(student)
            return

    print("Student not found.")


# Update Student
def update_student():
    stid = input("Enter Student ID to update: ")

    for student in students:
        if student["ID"] == stid:
            student["Name"] = input("Enter New Name: ")
            student["Age"] = int(input("Enter New Age: "))
            student["Branch"] = input("Enter New Branch: ")
            student["Marks"] = float(input("Enter New Marks: "))
            print("Student updated successfully")
            return

    print("Student not found.")


# Delete Student
def delete_student():
    stid = input("Enter Student ID to delete: ")

    for student in students:
        if student["ID"] == stid:
            students.remove(student)
            print("Student deleted successfully")
            return

    print("Student not found.")


# Main Menu
while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice! Please try again.")