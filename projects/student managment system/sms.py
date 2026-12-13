# Student Management System

# Add students Function
def add_students():
    student_name = input("Enter student name: ")
    student_roll_no = int(input("Enter student roll number: "))
    student_course = input("Enter student course: ")

    file = open("student.txt", "a")
    file.write(f"Student Name: {student_name}\n")
    file.write(f"Student Roll Number: {student_roll_no}\n")
    file.write(f"Student Course: {student_course}\n\n")
    file.close()

# View Student Details Function
def view_student_details():
    file = open("student.txt", "r")
    data = file.read()
    print(data)

# Delete student details function

# Delete student details function
def delete_student():
    delete_roll_no = input("Enter student roll number to delete: ")

    file = open("student.txt", "r")
    data = file.read()
    file.close()

    records = data.strip().split("\n\n")

    updated_records = []
    found = False

    for record in records:

        if "Student Roll Number: " + delete_roll_no in record.split("\n"):
            print("Student Found!")
            found = True

        else:
            updated_records.append(record)

    # Write back to file AFTER the loop
    file = open("student.txt", "w")

    for r in updated_records:
        file.write(r + "\n\n")

    file.close()

    if found:
        print("Student Deleted Successfully! ✅")
    else:
        print("Student Not Found! ❌")

while True:
    print("1: Add Student")
    print("2: View Student Details")
    print("3: Delete Student")
    print("4: Exit the program")

    choice = input("Enter your choise: ")

    if choice == "1":
       add_students()

    elif choice == "2":
        view_student_details()

    elif choice == "3":
        delete_student()
    
    elif choice == "4":
        print("Existing the program...")
        break
    else:
        print("Invalid Choice ❌")

