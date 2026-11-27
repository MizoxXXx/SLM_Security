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
    if command == 'help':
        return 'Available commands: help, exit, exit_all, exit_all_but_this, exit_all_but_this_and_this'
    elif command == 'exit':
        return 'Exiting'
    elif command == 'exit_all':
        return 'Exiting all'
    elif command == 'exit_all_but_this':
        return 'Exiting all but this'
    elif command == 'exit_all_but_this_and_this':
        return 'Exiting all but this and this'
    else:
        return 'Invalid command'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)