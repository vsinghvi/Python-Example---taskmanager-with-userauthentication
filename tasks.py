import json
import os
from tabulate import tabulate

def Task_Menu(username):
    '''
    Main function to run the task manager program, it will call the main function to authenticate and authorize the user, 
    if the user is authenticated and authorized, it will print a message and exit the program, otherwise it will exit the program
    '''
    print(f"Task Manager for user - {username}")
    print("-" * 40 )
    print("1. Add a Task")
    print("2. View Tasks")
    print("3. Delete a Task")
    print("4. Mark a Task as Completed")
    print("5. Logout")
    print("-" * 40 )

    option = input("Choose an option(1-5):").strip()

    if(option == "1"):    
        add_Task(username)
    elif(option == "2"):    
        view_Tasks(username)      
    elif(option == "3"): 
        delete_Task(username)   
    elif(option == "4"):    
        mark_Task_Completed(username)
    elif(option == "5"):    
        print("Logging out... ok bye!") 
        return
    else:
        print("Invalid option. Please choose a valid option (1-5).")
    return

def get_Tasks(username,filename = "tasks.json"):
    '''get the tasks for the user from the json file, if the file does not exist it creates a new file and returns an empty list, 
    if the file exists it loads the existing tasks and returns the list of tasks for the user'''
    print(f"Getting tasks for user: {username}")
    if os.path.exists(filename):
        with open(filename, "r") as json_file:
            all_tasks = json.load(json_file)
            return all_tasks.get(username, [])
    return []

def save_Tasks(username, tasks, filename="tasks.json"):
    '''saves the tasks for the user to the json file, if the file does not exist it creates a new file and saves the tasks, 
    if the file exists it loads the existing tasks and appends the new tasks to the list and saves it back to the file'''  
    
    if os.path.exists(filename):
        with open(filename, "r") as json_file:
            all_tasks = json.load(json_file)
            all_tasks[username] = tasks
    else:
        all_tasks = {}

    with open(filename, "w") as json_file:
        json.dump(all_tasks, json_file, indent = 4)

    print(f"Saving tasks for user: {username}")


def add_Task(username):
    print("Add a Task")
    print("*" * 40 )

    tasks = get_Tasks(username)

    taskName = input("Enter Task Name: ").strip()
    taskDescription = input("Enter Task Description: ").strip()
    if(taskName == ""):
        # check if task name is empty and if it is print error message and return
        print("Task name cannot be empty. Please try again.")
        return
    if(taskDescription == ""):
        # check if task description is empty and if it is print error message and return
        print("Task description cannot be empty. Please try again.")
        return
    task = {
        "taskId": len(tasks) + 1,
        "taskname": taskName,
        "taskdesc": taskDescription,
        "status": "Pending"
    }
    tasks.append(task)
    save_Tasks(username, tasks, filename="tasks.json")
    print(f"Task '{taskName}' added successfully.")

def view_Tasks(username):
    print("View Tasks")
    print("*" * 40)

    all_tasks = get_Tasks(username)
    if not all_tasks:
        print("No tasks found.")
        return
    else:
        data = [[task['taskId'], task['taskname'], task['taskdesc'], task['status']] for task in all_tasks]
        headers = ["Task ID", "Task Name", "Task Description", "Task Status"]
        print(tabulate(data, headers=headers, tablefmt="grid")) 

def delete_Task(username):
    print("Delete a Task") 
    print("*" * 40) 

    try:
        task_id = int(input("Enter the Task ID to delete: "))
    except ValueError:
        print("Invalid input. Please enter a valid Task ID.")
        return

    all_tasks = get_Tasks(username)
    if not all_tasks:
        print("No tasks found.")
        return
    else:
        for i, task in enumerate(all_tasks):
            if task['taskId'] == task_id:
                # remove the task from the list of tasks
                all_tasks.pop(i)
                # update the taskId for the remaining tasks after the deleted task
                for j in range(i, len(all_tasks)):
                    all_tasks[j]['taskId'] -= 1
                # save the updated tasks to the json file
                save_Tasks(username, all_tasks, filename="tasks.json")
                print(f"Task ID {task_id} deleted.")
                return
        print(f"Task ID {task_id} not found.")

def mark_Task_Completed(username):
    print("Mark a Task as Completed")  
    print("*" * 40)
    try:
        task_id = int(input("Enter the Task ID to mark as completed: "))
    except ValueError:
        print("Invalid input. Please enter a valid Task ID.")
        return

    all_tasks = get_Tasks(username)
    if not all_tasks:
        print("No tasks found.")
        return
    else:
        for task in all_tasks:
            if task['taskId'] == task_id:
                task['status'] = "Completed"
                save_Tasks(username, all_tasks, filename="tasks.json")
                print(f"Task ID {task_id} marked as completed.")
                return
        print(f"Task ID {task_id} not found.")

