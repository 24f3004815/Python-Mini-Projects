student = {}

while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View student")
    print("3. Check Result")
    print("4. Exit")

    choice = int(input("Enter your choice : "))
    #add student 
    if choice == 1:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks 
        print(f"{name} Successfully Added!")
    
    #View Student
    elif choice == 2:
        if not student:
            print("No student found !")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # Check Result
    elif choice == 3:
        s_name = input("Enter the name of the student to check result: ")

        if s_name in student:
            s_marks = student[s_name]

            if s_marks >= 40:
                print("Pass", s_marks)
            else:
                print("Fail", s_marks)

        else:
            print("Student not found")

    #exit code 
    elif choice == 4:
        print("---ThankYou for coming---")
        break 

    else:
        print("INVALID CHOICE")
