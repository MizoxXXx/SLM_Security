import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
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
    else:
        try:
            subprocess.run(command, shell=True, check=True)
        except subprocess.CalledProcessError as e:
            print(f"Error executing command: {e}")
        except FileNotFoundError:
            print("Command not found. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    executeCommand()