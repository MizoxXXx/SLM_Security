import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    validateCommand(command)
    executeCommand(command)

def validateCommand(command):
    '''
    Validate the command entered by the user
    '''
    if command == "exit":
        exit()