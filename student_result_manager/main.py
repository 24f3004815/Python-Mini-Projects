student = {}

while True:
    print("\n----- STUDENT MANAGER APP -----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    # Menu input validation
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid integer.")
        continue

    # Add Student
    if choice == 1:
        name = input("Enter student name: ").strip()

        # Check empty name
        if not name:
            print("Student name cannot be empty!")
            continue

        # Check duplicate student
        if name in student:
            print("Student already exists!")
            continue

        # Marks input validation
        try:
            marks = int(input("Enter marks: "))
        except ValueError:
            print("Marks must be an integer!")
            continue

        # Marks range validation
        if 0 <= marks <= 100:
            student[name] = marks
            print(f"{name} Successfully Added!")
        else:
            print("Marks must be between 0 and 100!")

    # View Student
    elif choice == 2:
        if not student:
            print("No student found!")
        else:
            print("\n----- STUDENT RECORDS -----")

            for name, marks in student.items():
                print(name, ":", marks)

    # Check Result
    elif choice == 3:
        s_name = input("Enter student name: ").strip()

        if s_name in student:
            s_marks = student[s_name]

            if s_marks >= 40:
                print("Pass", s_marks)
            else:
                print("Fail", s_marks)

        else:
            print("Student not found!")

    # Exit
    elif choice == 4:
        print("--- Thank You for coming ---")
        exit()

    # Invalid menu choice
    else:
        print("INVALID CHOICE")