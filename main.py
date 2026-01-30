from database import create_table
from student import add_student, view_students, delete_student

create_table()

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        roll = input("Roll No: ")
        dept = input("Department: ")
        marks = int(input("Marks: "))
        add_student(name, roll, dept, marks)
        print("✅ Student added successfully")

    elif choice == "2":
        students = view_students()
        print("\nID | Name | Roll | Dept | Marks")
        print("-" * 40)
        for s in students:
            print(s)

    elif choice == "3":
        roll = input("Enter roll number to delete: ")
        delete_student(roll)
        print("🗑 Student deleted")

    elif choice == "4":
        print("👋 Exiting...")
        break

    else:
        print("❌ Invalid choice")