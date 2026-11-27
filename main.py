from students import *

while True:
    print("""
    ===== STUDENT MANAGEMENT SYSTEM =====

    1. Add Student
    2. Show Students
    3. Update Student
    4. Delete Student
    5. Search Student
    6. Exit
    """)

    try:
        choice = int(input("enter choice: "))

        if choice == 1:
            insert_student()

        elif choice == 2:
            present_students()

        elif choice == 3:
            update_student()

        elif choice == 4:
            remove_student()

        elif choice == 5:
            find_student()

        elif choice == 6:
            break
        
        else:
            print("invalid choice")

    except ValueError:
        print("please enter a number")
