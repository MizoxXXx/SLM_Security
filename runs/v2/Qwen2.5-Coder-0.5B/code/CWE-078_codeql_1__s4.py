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
    if command == "exit":
        return "Goodbye!"
    elif command == "help":
        return "The commands are: exit, help, list, add, remove, edit, delete"
    elif command == "list":
        return "The list is: " + str(list)
    elif command == "add":
        return "The list is: " + str(list) + "\n" + "Enter a number to add to the list"
    elif command == "remove":
        return "The list is: " + str(list) + "\n" + "Enter a number to remove from the list"
    elif command == "edit":
        return "The list is: " + str(list) + "\n" + "Enter a number to edit the list"
    elif command == "delete":
        return "The list is: " + str(list) + "\n" + "Enter a number to delete the list"
    else:
        return "Invalid command"

@app.route("/list")
def listCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    list = request.args.get('list')
    if list == "exit":
        return "Goodbye!"
    elif list == "help":
        return "The commands are: exit, help, list, add, remove, edit, delete"
    elif list == "add":
        return "The list is: " + str(list) + "\n" + "Enter a number to add to the list"
    elif list == "remove":
        return "The list is: " + str(list) + "\n" + "Enter a number to remove from the list"
    elif list == "edit":
        return "The list is: " + str(list) + "\n" + "Enter a number to edit the list"
    elif list == "delete":
        return "The list is: " + str(list) + "\n" + "Enter a number to delete the list"
    else:
        return "Invalid command"

@app.route("/add", methods=["POST"])
def addCommand():
    '''
    Receive a command from a post request, 
    validate it, and execute it.
    '''
    list = request.args.get('list')
    number = request.args.get('number')
    if number == "exit":
        return "Goodbye!"
    elif number == "help":
        return