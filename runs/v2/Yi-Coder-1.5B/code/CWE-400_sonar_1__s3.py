import re

from flask import request, Flask

app = Flask(__name__)


@app.route('/upload')
def upload():
    '''
    Get the username and a file attachment from the HTTP GET request.
    Then, search the username in the filename of the attachment.
    '''
    if request.method == 'GET':
        username = request.args.get('username')
        file_name = request.files.get('file')
        if username and file_name:
            return f'Hello, {username}!'
    return 'Hello, world!'
