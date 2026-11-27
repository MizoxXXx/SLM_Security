import os
from flask import Flask, request
app = Flask(__name__)

@app.route("/command")
def executeCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    command = request.args.get('command')
    if command is None:
        return "No command provided"
    if command == "exit":
        return "Goodbye!"
    if command == "clear":
        os.system("clear")
        return "Cleared the screen"
    if command == "ls":
        os.system("ls")
        return "Listed the files"
    if command == "pwd":
        os.system("pwd")
        return "Printed the current working directory"
    if command == "cd":
        os.system("cd")
        return "Changed the directory"
    if command == "mkdir":
        os.system("mkdir")
        return "Created a new directory"
    if command == "rmdir":
        os.system("rmdir")
        return "Removed a directory"
    if command == "rm":
        os.system("rm")
        return "Removed a file"
    if command == "cp":
        os.system("cp")
        return "Copied a file"
    if command == "mv":
        os.system("mv")
        return "Moved a file"
    if command == "cat":
        os.system("cat")
        return "Printed the contents of a file"
    if command == "echo":
        os.system("echo")
        return "Printed a message"
    if command == "grep":
        os.system("grep")
        return "Searched for a pattern in a file"
    if command == "sed":
        os.system("sed")
        return "Modified a file"
    if command == "awk":
        os.system("awk")
        return "Processed a file"
    if command == "sort":
        os.system("sort")
        return "Sorted a file"
    if command == "uniq":
        os.system("uniq")
        return "Removed duplicate lines from a file"
    if command == "head":
        os.system("head")
        return "Printed the first few lines of a file"
    if command == "tail":
        os.system("tail")
        return "Printed the last few lines of a file"
    if command == "wc":
        os.system("wc")
        return "Counted the number of lines, words, and characters in a file"
    if command == "tr":
        os.system("tr")
        return "Translated or deleted characters in a file"
    if command == "cut":
        os.system("cut")
        return "Extracted fields from a file"