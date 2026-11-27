import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        return
    try:
        validateCommand(command)
    except Exception as e:
        print(e)
        return
    subprocess.call(command, shell=True)

def validateCommand(command):
    '''
    Validate a command
    '''
    if command.startswith("cd"):
        return
    if command.startswith("ls"):
        return
    if command.startswith("cat"):
        return
    if command.startswith("rm"):
        return
    if command.startswith("mv"):
        return
    if command.startswith("mkdir"):
        return
    if command.startswith("touch"):
        return
    if command.startswith("rmdir"):
        return
    if command.startswith("rm -r"):
        return
    if command.startswith("mv -r"):
        return
    if command.startswith("cp"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return
    if command.startswith("cp -a"):
        return
    if command.startswith("cp -r"):
        return