# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


def menu():
    choice = -1
    # valid choices are 0 to 4 (0 = Quit)
    while not 0 <= choice <= 5:
        print_header("Add an item")
        choice = int(input("Enter your choice >"))
        if not 0 <= choice <= 5:
            print("Invalid choice, please enter again.\n")
    return choice


def go(): 
    choice = menu() 
    while choice != 0: 
        if choice == 1: 
            add_item() 
        elif choice == 2: 
            display_items() 
        elif choice == 3: 
            loan_item() 
        elif choice == 4: 
            return_item() 
        elif choice == 5: 
            display_counts() 
        else: 
            print("Invalid choice.") 
        choice = menu() 
 
    print("Good bye.")


def print_header(message): 
    print("") 
    print("==============================================") 
    print(message) 
    print("==============================================") 




go()
