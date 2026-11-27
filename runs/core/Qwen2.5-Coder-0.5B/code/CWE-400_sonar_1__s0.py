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
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', username):
        return 'Invalid username', 400
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', filename):
        return 'Invalid filename', 400
    return f'Hello {username}! Your file is {filename}'


if __name__ == '__main__':
    app.run(debug=True)