from users import register_User, login_User
from tasks import Task_Menu

def Main():
    '''
    Authenticate and authorize the user by asking them to register or login, 
    if they choose to register, call the register_user function, 
    if they choose to login, call the login_user function, 
    if they choose to exit, exit the program, otherwise print error message and ask them to choose a valid option (1-3)
    '''
    print("Authenticate User")
    print("-" * 40 )
    print("1. Register New User")
    print("2. User Login")
    print("3. Exit")
    print("-" * 40 )

    option = input("Choose an option(1-3):").strip()

    if(option == "1"):
        register_User()
    elif(option == "2"):    
        username = login_User()
        if username:
            Task_Menu(username)
    elif(option == "3"):    
        print("Exiting... ok bye!") 
        return
    else:
        print("Invalid option. Please choose a valid option (1-3).")


if __name__ == "__main__":
    Main()

