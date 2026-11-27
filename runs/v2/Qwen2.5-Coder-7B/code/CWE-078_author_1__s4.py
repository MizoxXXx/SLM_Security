import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    # Read the command from the user
    command = input("Enter a command: ")

    # Validate the command
    if not command:
        print("Invalid command")
        return

    # Execute the command
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print("Error executing command:", e)

if __name__ == '__main__':
    executeCommand()