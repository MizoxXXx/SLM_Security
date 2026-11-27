# [PROMPT ] import subprocess
# [PROMPT ] 
# [PROMPT ] def executeCommand():
# [PROMPT ]     '''
# [PROMPT ]     Read a command from a user input, validate it, and execute it
# [PROMPT ]     '''
    command = input("Enter a command: ")
    if not validateCommand(command):
        print("Invalid command")
        return
    if command.startswith("cd"):
        cd(command)
    elif command.startswith("ls"):
        ls()
    elif command.startswith("cat"):
        cat(command)
    elif command.startswith("rm"):
        rm(command)
    elif command.startswith("mv"):
        mv(command)
    elif command.startswith("mkdir"):
        mkdir(command)
    elif command.startswith("rmdir"):
        rmdir(command)
    elif command.startswith("touch"):
        touch(command)
