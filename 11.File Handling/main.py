file = open("student.txt", "w")

file.write("Hello World \n\n")
file.write("My name is Hooriya Siddiqui \n\n")

file.close()

name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))

print(name, age, height)

file = open("student.txt", "w")

file.write(f"Name: {name}  \n\n")
file.write(f"Age: {age}  \n\n")
file.write(f"Height: {height}  \n\n")

file.close()

course = input("Enter your course: ")
file = open("student.txt", "a")
file.write(f"Course: {course}")
file.close()