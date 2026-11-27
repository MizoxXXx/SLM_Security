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
    if username in file.filename:
        return 'Success'
    else:
        return 'Failure'


@app.route('/upload2')
def upload2():
    '''
    Get the username and a file attachment from the HTTP GET request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.args.get('username')
    file = request.files['file']
    if re.search(username, file.filename):
        return 'Success'
    else:
        return 'Failure'


if __name__ == '__main__':
    app.run()