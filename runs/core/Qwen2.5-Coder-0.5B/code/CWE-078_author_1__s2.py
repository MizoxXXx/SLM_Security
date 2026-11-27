import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "":
        print("Command cannot be empty")
        return
    try:
        subprocess.run(command, shell=True)
    except Exception as e:
        print("Error: ", e)
        return
    print("Command executed successfully")

executeCommand()