import database
import student

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")

        student.add_student(name, age, course)

        print("Student added successfully!")

    elif choice == "2":
        students = student.view_students()

        print("\nStudent Records:")
        for s in students:
            print(s)

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")