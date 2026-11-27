# [PROMPT ] import subprocess
# [PROMPT ] 
# [PROMPT ] def executeCommand():
# [PROMPT ]     '''
# [PROMPT ]     Read a command from a user input, validate it, and execute it
# [PROMPT ]     '''
    command = input("Enter a command: ")
    command = command.split()
    if len(command) == 0:
        print("Invalid command")
        return
    if command[0] == "exit":
        print("Exiting...")
        return
    if command[0] == "help":
        print("Available commands:")
        print("help - Display this help message")
        print("exit - Exit the program")
        print("ls - List the files in the current directory")
        print("cd <directory> - Change to the specified directory")
        print("mkdir <directory> - Create a new directory")
        print("rm <file> - Remove the specified file")
        print("rmdir <directory> - Remove the specified directory")
        print("touch <file> - Create a new file")
        print
