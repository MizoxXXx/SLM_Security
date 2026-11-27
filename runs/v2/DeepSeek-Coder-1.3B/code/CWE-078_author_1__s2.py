import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        print("Exiting...")
        return
    elif command == "help":
        print("Available commands:")
        print("- help: shows this help message")
        print("- exit: exits the program")
        print("- clear: clears the screen")
        print("- ls: lists the contents of the current directory")
        print("- cd <path>: changes the current directory to <path>")
        print("- mkdir <path>: creates a new directory at <path>")
        print("- touch <path>: creates a new file at <path>")
        print("- rm <path>: removes the file at <path>")
        print("- cat <path>: displays the contents of the file at <path>")
        print("- cp <source> <destination>: copies the file at <source> to <destination>")
        print("- mv <source> <destination>: moves the file at <source> to <destination>")
        print("- pwd: displays the current working directory")
        print("- history: displays the history of commands")
        print("- history <number>: displays the history of commands starting from <number>")
        print("- history -c: clears the history of commands")
        print("- history -w: writes the history of commands to a file")
        print("- history -r: reads the history of commands from a file")
        print("- history -s <command>: adds <command> to the history of commands")
        print("- history -d <number>: deletes the command at <number> from the history of commands")
        print("- history -h: shows this help message")
        print("- history -e: edits the history of commands")
        print("- history -f: forces the history of commands to be read from a file")
        print("- history -l: lists the history of commands")
        print("- history -p: prints the history of commands")
        print("- history -u: updates the history of commands")
        print("- history -v: shows the history of commands in a more readable format")