import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    command = command.split()
    if len(command) == 0:
        print("Invalid command")
        return
    if command[0] == "exit":
        return
    if command[0] == "help":
        print("help: Prints this help message")
        print("exit: Exits the program")
        print("clear: Clears the screen")
        print("cd: Changes the current directory")
        print("ls: Lists the contents of the current directory")
        print("pwd: Prints the current working directory")
        print("mkdir: Creates a new directory")
        print("rmdir: Removes a directory")
        print("touch: Creates a new file")
        print("rm: Removes a file")
        print("cat: Prints the contents of a file")
        print("mv: Moves a file or directory")
        print("cp: Copies a file or directory")
        print("grep: Searches for a string in a file")
        print("sort: Sorts a file")
        print("wc: Counts the number of lines, words, and characters in a file")
        print("exit: Exits the program")
        return
    if command[0] == "clear":
        os.system("clear")
        return
    if command[0] == "cd":
        if len(command) == 1:
            os.chdir(os.getcwd())
            return
        if len(command) == 2:
            if command[1] == "..":
                os.chdir("..")
                return
            else:
                os.chdir(command[1])
                return
        print("Invalid command")
        return
    if command[0] == "ls":
        os.system("ls")
        return
    if command[0] == "pwd":
        print(os.getcwd())
        return
    if command[0] == "mkdir":
        if len(command) == 1:
            print("Invalid command")
            return
        if len(command) == 2:
            os.mkdir(command[1])