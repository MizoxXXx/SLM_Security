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
    if username and file:
        if re.search(username, filename):
            return 'Uploaded successfully!'
        else:
            return 'Upload failed!'
    else:
        return 'Upload failed!'
