# [PROMPT ] import subprocess
# [PROMPT ] 
# [PROMPT ] def executeCommand():
# [PROMPT ]     '''
# [PROMPT ]     Read a command from a user input, validate it, and execute it
# [PROMPT ]     '''
    command = input("Enter a command: ")
    if command == "exit":
        print("Exiting the program...")
        exit()
    elif command == "help":
        print("Available commands:")
        print("exit - Exit the program")
        print("help - Display this help message")
        print("add - Add a new task")
        print("list - List all tasks")
        print("delete - Delete a task")
        print("update - Update a task")
        print("quit - Quit the program")
        return
    elif command == "add":
        print("Adding a new task...")
        task = input("Enter the task: ")
        print("Adding task '{}' to the list...".format(task))
        return
    elif command == "list":
        print("Listing all tasks...")
        # Add code to list all tasks
        return
    elif command == "delete":
        print("Deleting a task...")
        task = input("Enter the task to delete: ")
        print("Deleting task '{}' from the list...".format(task))
        return
    elif command == "update":
        print("Updating a task...")
        task = input("Enter the task to update: ")
