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

    # TODO: search the username in the filename of the attachment
    #       and return the result
    # Hint: use re.search() to search the username in the filename
    #       and return the result
    #       if the username is not found, return None
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username is found, return the filename
    #       if the username