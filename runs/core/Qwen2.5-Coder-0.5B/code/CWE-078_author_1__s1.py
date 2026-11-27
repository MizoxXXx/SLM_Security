import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        exit()
    elif command == "help":
        print("Available commands: exit, help, ls, cd, pwd, cd ..")
    else:
        try:
            subprocess.run(command, shell=True)
        except subprocess.CalledProcessError:
            print("Command not found. Please try again.")
            executeCommand()

executeCommand()