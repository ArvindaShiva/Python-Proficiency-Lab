students = []


def insert_student():
    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    dept = input("Enter student department: ")
    marks = int(input("Enter student marks: "))

    student = {
        "ID": student_id,
        "Name": name,
        "Department": dept,
        "Marks": marks
    }

    students.append(student)
    print("Student added successfully.")


def display_students():
    if len(students) == 0:
        print("No student records available.")
        return

    print("--------------------------------")
    print("Student Details")

    for student in students:
        print("ID:", student["ID"])
        print("Name:", student["Name"])
        print("Department:", student["Department"])
        print("Marks:", student["Marks"])
        print("--------------------------------")


def update_student(student_id):
    found = False

    for student in students:
        if student["ID"] == student_id:
            found = True

            name = input("Enter new name: ")
            dept = input("Enter new department: ")
            marks = int(input("Enter new marks: "))

            student["Name"] = name
            student["Department"] = dept
            student["Marks"] = marks

            print("Student details updated successfully.")
            break

    if not found:
        print("Student with ID", student_id, "not found.")


def delete_student(student_id):
    found = False

    for student in students:
        if student["ID"] == student_id:
            students.remove(student)
            found = True

            print("Student with ID", student_id, "deleted successfully.")
            break

    if not found:
        print("Student with ID", student_id, "not found.")


# Main Menu

choice = 1

while choice != 0:
    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Insert Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("0. Exit")
    print("================================")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        insert_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        student_id = int(input("Enter student ID to update: "))
        update_student(student_id)

    elif choice == 4:
        student_id = int(input("Enter student ID to delete: "))
        delete_student(student_id)

    elif choice == 0:
        print("Exiting Student Management System...")

    else:
        print("Invalid choice. Please try again.")
