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
    file = request.files.get('file')
    filename = file.filename
    if not re.match(r'.*\.(jpg|jpeg|png)$', filename):
        return 'Invalid file type', 400
    if not username:
        return 'Username not provided', 400
    if not file:
        return 'File not provided', 400
    if not file.filename.startswith(username):
        return 'File does not match username', 400
    return 'File uploaded successfully', 200
