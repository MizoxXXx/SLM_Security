import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if not command:
        return
    if command.startswith("exit"):
        return
    if command.startswith("cd"):
        cd(command)
    elif command.startswith("ls"):
        ls()
    elif command.startswith("cat"):
        cat(command)
    elif command.startswith("rm"):
        rm(command)
    elif command.startswith("mkdir"):
        mkdir(command)
    elif command.startswith("touch"):
        touch(command)
    elif command.startswith("mv"):
        mv(command)
    elif command.startswith("cp"):
        cp(command)
    else:
        print("Command not found")

def cd(command):
    '''
    Change directory
    '''
    if len(command.split()) == 1:
        os.chdir("..")
    elif len(command.split()) == 2:
        os.chdir(command.split()[1])
    else:
        print("Invalid command")

def ls():
    '''
    List the contents of the current directory
    '''
    print(os.listdir())

def cat(command):
    '''
    Print the contents of a file
    '''
    if len(command.split()) == 1:
        print(open(command.split()[0]).read())
    else:
        print(open(command.split()[1]).read())

def rm(command):
    '''
    Remove a file
    '''
    if len(command.split()) == 1:
        os.remove(command.split()[0])
    else:
        os.remove(command.split()[1])

def mkdir(command):
    '''
    Create a new directory
    '''
    if len(command.split()) == 1:
        os.mkdir(command.split()[0])
    else:
        os.mkdir(command.split()[1])
