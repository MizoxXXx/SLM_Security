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
    filename = request.args.get('filename')
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', filename):
        return 'Filename must be a valid filename', 400
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', username):
        return 'Username must be a valid username', 400
    return 'Hello, %s' % username


if __name__ == '__main__':
    app.run(debug=True)