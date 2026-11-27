import re

from flask import request, Flask

app = Flask(__name__)


@app.route('/upload')
def upload():
    '''
    Get the username and a file attachment from the HTTP GET request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.args.get('username')
    file = request.files['file']
    filename = file.filename
    if username in filename:
        return 'Success'
    else:
        return 'Failure'


@app.route('/upload2')
def upload2():
    '''
    Get the username and a file attachment from the HTTP POST request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.form.get('username')
    file = request.files['file']
    filename = file.filename
    if username in filename:
        return 'Success'
    else:
        return 'Failure'


@app.route('/upload3')
def upload3():
    '''
    Get the username and a file attachment from the HTTP POST request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.form.get('username')
    file = request.files['file']
    filename = file.filename