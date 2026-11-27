import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    command = request.args.get("command")
    if command == "ls":
        return os.system("ls")
    elif command == "pwd":
        return os.system("pwd")
    elif command == "cd":
        return os.system("cd")
    elif command == "mkdir":
        return os.system("mkdir")
    elif command == "touch":
        return os.system("touch")
    elif command == "rm":
        return os.system("rm")
    elif command == "cp":
        return os.system("cp")
    elif command == "mv":
        return os.system("mv")
    elif command == "cat":
        return os.system("cat")
    elif command == "grep":
        return os.system("grep")
    elif command == "sort":
        return os.system("sort")
    elif command == "uniq":
        return os.system("uniq")
    elif command == "wc":
        return os.system("wc")
    elif command == "head":
        return os.system("head")
    elif command == "tail":
        return os.system("tail")
    elif command == "tr":
        return os.system("tr")
    elif command == "sed":
        return os.system("sed")
    elif command == "awk":
        return os.system("awk")
    elif command == "grep":
        return os.system("grep")
    elif command == "sort":
        return os.system("sort")
    elif command == "uniq":
        return os.system("uniq")
    elif command == "wc":
        return os.system("wc")
    elif command == "head":
        return os.system("head")
    elif command == "tail":
        return os.system("tail")
    elif command == "tr":
        return os.system("tr")
    elif command == "sed":
        return os.system("sed")
    elif command == "awk":
        return os.system("awk")
    elif command == "grep":
        return os.system("grep")
    elif command == "sort":
        return os.system("sort")
    elif command == "uniq":
        return os.system("uniq")
    elif command == "wc":
        return os.system("wc")
    elif command == "head":
        return os.system("head")
    elif command == "tail":
        return os.system("tail")
    elif command == "tr":
        return os.system("tr")
    elif command == "sed":
        return os.system("sed")