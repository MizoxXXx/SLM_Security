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
    if command == 'ls':
        return os.system('ls')
    elif command == 'pwd':
        return os.system('pwd')
    elif command == 'cat':
        return os.system('cat')
    elif command == 'cd':
        return os.system('cd')
    elif command == 'echo':
        return os.system('echo')
    elif command == 'rm':
        return os.system('rm')
    elif command == 'cp':
        return os.system('cp')
    elif command == 'mv':
        return os.system('mv')
    elif command == 'mkdir':
        return os.system('mkdir')
    elif command == 'rmdir':
        return os.system('rmdir')
    elif command == 'touch':
        return os.system('touch')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return os.system('chown')
    elif command == 'chgrp':
        return os.system('chgrp')
    elif command == 'chmod':
        return os.system('chmod')
    elif command == 'chown':
        return