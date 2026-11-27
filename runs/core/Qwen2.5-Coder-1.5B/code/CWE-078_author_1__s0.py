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
    Validate a command
    '''
    if command == "exit":
        exit()