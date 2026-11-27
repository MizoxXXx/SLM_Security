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
    file.save('./uploads/' + username + '.txt')
    with open('./uploads/' + username + '.txt') as f:
        return f.read()


@app.route('/search')
def search():
    '''
    Get the username and a search term from the HTTP GET request.
    Then, search the username in the file of the attachment.
    '''
    username = request.args.get('username')
    search_term = request.args.get('search_term')
    with open('./uploads/' + username + '.txt') as f:
        return f.read().count(search_term)


if __name__ == '__main__':
    app.run