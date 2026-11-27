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
    if file:
        filename = file.filename
        if re.search(r'^(?P<username>\w+)$', filename):
            return f'Hello, {username}!'
        else:
            return 'Invalid filename!'
    else:
        return 'No file uploaded!'


if __name__ == '__main__':
    app.run(debug=True)