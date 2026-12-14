import os

while True:
    x = input("Enter what you want to pronounce :\n press 'q' to exit \n ")
    if x == "q":
        break 
    command = f"spd-say '{x}' "
    os.system(command)