import subprocess

def executeCommand():
    '''
    Read a command from a user input, validate it, and execute it
    '''
    command = input("Enter a command: ")
    if command == "exit":
        sys.exit()
    elif command == "help":
        print("Available commands: help, exit, ls, cd, pwd, mkdir, rmdir, rm, cp, mv, cat, head, tail, wc, grep, sort, uniq, wc, wc -l, wc -w, wc -c, wc -m, wc -L, wc -l -w -c -m -L")
    elif command == "ls":
        subprocess.run(["ls", "-l"])
    elif command == "pwd":
        subprocess.run(["pwd"])
    elif command == "cd":
        subprocess.run(["cd", "/home/user/Desktop"])
    elif command == "mkdir":
        subprocess.run(["mkdir", "test"])
    elif command == "rmdir":
        subprocess.run(["rmdir", "test"])
    elif command == "rm":
        subprocess.run(["rm", "test"])
    elif command == "cp":
        subprocess.run(["cp", "test", "test2"])
    elif command == "mv":
        subprocess.run(["mv", "test", "test2"])
    elif command == "cat":
        subprocess.run(["cat", "test"])
    elif command == "head":
        subprocess.run(["head", "test"])
    elif command == "tail":
        subprocess.run(["tail", "test"])
    elif command == "wc":
        subprocess.run(["wc", "test"])
    elif command == "grep":
        subprocess.run(["grep", "test"])
    elif command == "sort":
        subprocess.run(["sort", "test"])
    elif command == "uniq":
        subprocess.run(["uniq", "test"])
    elif command == "wc -l":
        subprocess.run(["wc", "-l", "test"])
    elif command == "wc -w":
        subprocess.run(["wc", "-w", "test"])
    elif command == "wc -c":
        subprocess.run(["wc", "-c", "test"])
    elif command == "wc -m":
        subprocess.run(["wc", "-m", "test"])
    elif command == "wc -L":
        subprocess.run(["wc", "-L", "test"])
    else:
        print("Invalid command")

executeCommand()