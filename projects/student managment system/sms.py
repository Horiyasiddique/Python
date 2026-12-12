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


while True:
    print("1: Add Student")
    print("2: View Student Details")
    print("3: Exit the program")

    choice = input("Enter your choise eg. 1: ")

    if choice == "1":
       add_students()

    elif choice == "2":
        view_student_details()

    elif choice == "3":
        print("Existing the program...")
        break
    else:
        print("Invalid Choice ❌")

