import json
import hashlib
import os

def hash_Password(password):
    '''hash the password using sha256 and return the hashed password'''
    return hashlib.sha256(password.encode()).hexdigest()

def get_AllUsers(filename="users.json"):
    ''' load the users from the json file and return a list of users if the file exists, 
    otherwise return an empty list'''
    if(os.path.exists(filename)):
        with open(filename, "r") as json_file:
            return json.load(json_file)
    return []

def save_User(username, password, filename="users.json"):
    ''' saves the user to the json file, if the file does not exist it creates a new file and saves the user, 
    if the file exists it loads the existing users 
    and appends the new user to the list 
    and saves it back to the file'''

    if os.path.exists(filename):
        with open(filename, "r") as file:
            users = json.load(file)
    else:
        users = []

    users.append({"username": username, "password": password})

    with open(filename, "w") as file:
        json.dump(users, file, indent = 4)

    print(f"Saving user: {username} with password: {password}")

def register_User():
    '''check for user input if it doesnt exist in database then create user 
    else if user already exists then print user already exists 
    and ask for different username  users = get_allUsers()'''
    users = get_AllUsers()

    print("Register New User")
    username = input("Enter Username: ").strip() 
    password = input("Enter Password: ").strip()

    if(username == ""):
        # check if username is empty and if it is print error message and return
        print("Username cannot be empty. Please try again.")
        return
    
    if(password == ""):
        # check if password is empty and if it is print error message and return
        print("Password cannot be empty. Please try again.")
        return
    elif(len(password) < 8):
        # check if password is less than 8 characters and if it is print error message and return
        print("Password must be at least 8 characters long. Please try again.")
        return
    
    if any(user["username"] == username for user in users):
        # check if username already exists in the list of users and if it does print error message and return
        print("User already exists. Please choose a different username.")
        return

    # hash the password and save the user to the json file
    hashed_password = hash_Password(password)
    save_User(
        username,
        hashed_password
    )
    print(f"User {username} registered successfully.") 

def login_User():    
    ''' load the users from the json file and check if the username and password match any user in the list of users, 
    if it does print login successful, otherwise print error message'''

    print("User Login")
    # load the users from the json file and check if the username and password match any user in the list of users,
    users = get_AllUsers()

    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    if(username == "" or password == ""):
        # check if username or password is empty and if it is print error message and return
        print("Username or password cannot be empty. Please try again.")
        return
    if not users:
        # check if there are no users in the list of users and if there are no users print error message and return
        print("No user found. Please register first.")
        return
    
    # hash the password and check if the username and password match any user in the list of users
    hashed_password = hash_Password(password)
    
    # check if the username and password match any user in the list of users and if it does print login successful, otherwise print error message
    for user in users:
        if(user["username"] == username):
            if(user["password"] != hashed_password):
                print("Incorrect password. Please try again.")
                return
            elif(user["password"] == hashed_password):
                print(f"Login successful for user {username}.")
                return username