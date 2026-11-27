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
        print("help - display this help message")
        print("exit - exit the program")
        print("clear - clear the screen")
        print("ls - list the files in the current directory")
        print("cd <directory> - change to the specified directory")
        print("pwd - print the current working directory")
        print("mkdir <directory> - create a new directory")
        print("rmdir <directory> - remove the specified directory")
        print("touch <file> - create a new file")
        print("rm <file> - remove the specified file")
        print("cat <file> - display the contents of the specified file")
        print("cp <file1> <file2> - copy the specified file1 to file2")
        print("mv <file1> <file2> - move the specified file1 to file2")
        print("chmod <file> <permission> - change the specified file's permission")
        print("chown <file> <user> - change the specified file's owner")
        print("chgrp <file> <group> - change the specified file's group")
        print("chmod <directory> <permission> - change the specified directory's permission")
        print("chown <directory> <user> - change the specified directory's owner")
        print("chgrp <directory> <group> - change the specified directory's group")
        print("chmod <file> <permission> - change the specified file's permission")
        print("chown <file> <user> - change the specified file's owner")
        print("chgrp <file> <group> - change the specified file's group")
        print("chmod <directory> <permission> - change the specified directory's permission")
        print("chown <directory> <user> - change the specified directory's owner")
        print("chgrp <directory> <group> - change the specified directory's group")
        print("chmod <file> <permission> - change the specified file's permission")