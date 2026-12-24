student = {}

while True:
    print("-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice")
    if choice > 0 and choice <=4:
        #add student 
        if choice == "1":
            name = input("Enter student name: ")
            marks = marks(input("Enter marks: "))
            student[name] = marks 
            print(f"{name} Successfully Added!")
        
        #View Student
        elif choice == '2':
            if not student:
                print("No student found !")
            else:
                for name, marks in student.items():
                    print(name, ":", marks)

        #Check Result 
        elif choice == '3':
            s_name = input("Enter the name of the student to check result : ")
            if student[marks]>40:
                print("Pass", marks)
            elif student[marks]<40:
                print("Fail", marks)
            else:
                print("Student not found")

        #exit code 
        else:
            print("---ThankYou for coming---")
            break 

    else:
        print("INVALID CHOICE")


    