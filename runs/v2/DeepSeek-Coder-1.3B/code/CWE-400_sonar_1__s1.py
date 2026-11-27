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
    file.save(file.filename)
    with open(file.filename, 'r') as f:
        for line in f:
            if username in line:
                return line


if __name__ == '__main__':
    app.run(debug=True)