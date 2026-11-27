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
        return 'Found username in filename'
    else:
        return 'Username not found in filename'


@app.route('/upload2')
def upload2():
    '''
    Get the username and a file attachment from the HTTP GET request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.args.get('username')
    file = request.files['file']
    filename = file.filename
    if re.search(username, filename):
        return 'Found username in filename'
    else:
        return 'Username not found in filename'


if __name__ == '__main__':
    app.run(debug=True)