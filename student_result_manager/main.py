student = {}

while True:
    print("-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice")

    #add student 
    if choice == "1":
        name = input("Enter student name: ")
        marks = marks(input("Enter marks: "))
        student[name] = marks 
        print(f"{name} Successfully Added!")
