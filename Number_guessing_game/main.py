import random

while True:
    try :
        user = int(input("Enter the number should be under 1 to 5:"))
    except:
        print("Invalid input")
        exit(0)
    comp = random.randint(1,5)
    c_won = 0
    u_won = 0
    tie = 0
    if user > 0 and user < 6:
        print("Computer choice :", comp)
        if user > comp:
            print("You Won !")
            u_won += 1
        elif user < comp:
            print("You lost")
            c_won += 1
        elif user == comp:
            print("Tie")
            tie+=1
        else:
            print("Something went wrong")
    else:
        print("Number must be under 1 to 5")

    print(f"Computer-Score : {c_won} \n Your-Score: {u_won} \n Tie : {tie}")

    choice= input("Do you want to continue the game ? y/n : \t")
    if choice == 'y':
        continue
    elif choice == 'n':
        break 
    else:
        print("Invalid INPUT")

    