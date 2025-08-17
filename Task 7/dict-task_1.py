student_data = {}

name = input("Enter your name: ")
age = int(input("Enter your age: "))
gender = input("Enter your gender: ")
courses = input("Enter courses (separate with commas): ")
student_data["Courses"] = [course.strip() for course in courses.split(",")]

# Display the bio-data neatly
print("\n         STUDENT BIO-DATA       ")
print(f"name:\t {name}")
print(f"Age:\t {age}")
print(f"Gender:\t {gender}")
print("Courses:")
