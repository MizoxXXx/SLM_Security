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
    file_attachment = request.files['file']
    filename = file_attachment.filename
    if username in filename:
        return 'OK'
    else:
        return 'NOK'


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)