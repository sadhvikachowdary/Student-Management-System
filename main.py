
students = []


# Save student records
def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(
                student["name"] + "," +
                student["roll_no"] + "," +
                student["department"] + "\n"
            )


# Load student records
def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                if len(parts) != 3:
                    continue

                name, roll_no, department = parts

                student = {
                    "name": name,
                    "roll_no": roll_no,
                    "department": department
                }

                students.append(student)

    except FileNotFoundError:
        pass


# Add student
def add_student():
    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    department = input("Enter department: ").strip()

    if not name or not roll_no or not department:
        print("All fields are required!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


# View students
def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found!")
        return

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Department:", student["department"])
        print("----------------------")


# Search student
def search_student():
    roll_no = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Department:", student["department"])
            return

    print("Student not found!")


# Update student
def update_student():
    roll_no = input("Enter roll number to update: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student Found!")

            new_name = input("Enter new name: ").strip()
            new_department = input("Enter new department: ").strip()

            if not new_name or not new_department:
                print("Fields cannot be empty!")
                return

            student["name"] = new_name
            student["department"] = new_department

            save_students()

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student():
    roll_no = input("Enter roll number to delete: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students()

            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main program
load_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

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
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")


