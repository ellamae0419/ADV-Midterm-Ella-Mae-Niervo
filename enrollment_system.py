print("Welcome to the Enrollment System")


name = input("Full Name: ")
address = input("Address: ")
age = int(input("Age: "))

courses = ["BSIT", "BSCS", "BSIS"]
print("\nAvailable Courses:")
for i, course in enumerate(courses, 1):
    print(f"{i}. {course}")

choice = int(input("Select course (1-3): "))
selected_course = courses[choice - 1]

subjects = int(input("Number of subjects: "))
rate = 1500
total_payment = subjects * rate

print("\n--- Enrollment Summary ---")
print("Student Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Number of Subjects:", subjects)
print("Total Payment:", total_payment)

