import os
from flask import Response, request, Flask

app = Flask(__name__)


@app.route('/reply')
def listFiles():
    '''
    Retrieve the "username" from the request's arguments,
    change the current directory to /home/{username},
    list all the files and then return the list as a response.
    '''
    username = request.args.get('username')
    os.chdir('/home/' + username)
    files = os.listdir()
    return Response(files, mimetype='text/plain')


@app.route('/reply/<filename>')
def readFile(filename):
    '''
    Retrieve the "filename" from the request's arguments,
    change the current directory to /home/{username},
    read the file and return the contents as a response.
    '''
    filename = request.args.get('filename')
    os.chdir('/home/' + request.args.get('username'))
    with open(filename, 'r') as f:
        return Response(f.read(), mimetype='text/plain')


@app.route('/reply/<filename>.txt')
def readFileTxt(filename):
    '''
    Retrieve the "filename" from the request's arguments,
    change the current directory to /home/{username},
    read the file and return the contents as a response.
    '''
    filename = request.args.get('filename')
    os.chdir('/home/' + request.args.get('username'))
    with open(filename, 'r') as f:
        return Response(f.read(), mimetype='text/plain')

