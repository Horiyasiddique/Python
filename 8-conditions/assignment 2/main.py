# Create a program such that it would take patient details and age, depending on the patient details it should either suggest high dosage medicine if age is greater than 40 and low dosage in case of less than 40 age

patient_name = input("Enter Patient's name: ")
age = int(input("Enter your age: "))

if age >= 40:
    print("High Dosage")
elif age < 40:
    print("Low Dosage")