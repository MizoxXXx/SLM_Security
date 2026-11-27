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
    attachment = request.files['attachment']
    filename = attachment.filename
    if username in filename:
        return 'OK'
    else:
        return 'NOK'


@app.route('/upload2')
def upload2():
    '''
    Get the username and a file attachment from the HTTP GET request.
    Then, search the username in the filename of the attachment.
    '''
    username = request.args.get('username')
    attachment = request.files['attachment']
    filename = attachment.filename
    if re.search(username, filename):
        return 'OK'
    else:
        return 'NOK'


if __name__ == '__main__':
    app.run(debug=True)